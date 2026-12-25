/*
 * SPDX-License-Identifier: GPL-3.0-only
 * MuseScore-Studio-CLA-applies
 *
 * MuseScore Studio
 * Music Composition & Notation
 *
 * Copyright (C) 2021 MuseScore Limited
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License version 3 as
 * published by the Free Software Foundation.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */

// ── Single-note bridge: harmonicAnnotation + analyzeNoteHarmonicContext ──────
//
// Implements the two single-note bridge functions declared in
// notationcomposingbridge.h.  Shared engraving helpers live in
// notationcomposingbridgehelpers.cpp; the bulk time-range scanner lives in
// notationharmonicrhythmbridge.cpp.

#include "notationcomposingbridge.h"
#include "notationanalysisinternal.h"
#include "notationcomposingbridgehelpers.h"

#include <algorithm>
#include <array>
#include <iterator>
#include <memory>
#include <optional>
#include <set>
#include <string>
#include <utility>
#include <vector>

#include "global/async/asyncable.h"          // the note seam's record cache subscribes to Score::changesChannel()

#include "engraving/dom/chord.h"
#include "engraving/dom/factory.h"
#include "engraving/dom/harmony.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/rest.h"
#include "engraving/dom/score.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/staff.h"
#include "engraving/dom/stafftext.h"
#include "engraving/editing/undo.h"          // UndoStack::currentIndex (decode-cache invalidation token)
#include "engraving/types/constants.h"

#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/key/keymodeanalyzer.h"
#include "composing/analysis/section/sectionanalyzer.h"
#include "composing/analysis/section/sectionrecordadapter.h"   // analyzeSectionFromRecord / regionFromRecordSegment (record path)
#include "composing/analysis/joint/jointnotationproducer.h"    // produceNotationRecord / noteView / NotationRecord
#include "composing/analysis/joint/jointboundedspan.h"         // produceBoundedNotationRecord (the status bar's request)
#include "composing/analysis/joint/jointdecoder.h"             // ChordCache (the note-seam record arm resolves alternatives)
#include "composing/icomposinganalysisconfiguration.h"
#include "modularity/ioc.h"

using namespace mu::engraving;
using mu::notation::internal::isChordTrackStaff;
using mu::notation::internal::staffIsEligible;
using mu::notation::internal::chordTrackExcludeStaves;
using mu::notation::internal::SoundingNote;
using mu::notation::internal::collectSoundingAt;
using mu::notation::internal::buildTones;
using mu::notation::internal::resolveKeyAndMode;
using mu::notation::internal::findTemporalContext;
using mu::notation::internal::scoreNoteSpelling;
using mu::composing::analysis::detectCadences;
using mu::composing::analysis::detectPivotChords;

namespace {

using mu::composing::analysis::keyModeScaleIntervals;
using mu::notation::internal::diatonicDegreeForRootPc;

static constexpr int kInitialRegionalLookBehindMeasures = 1;
static constexpr int kInitialRegionalLookAheadMeasures = 1;
static constexpr int kMaxRegionalExpansionSteps = 8;

void applySparseChordKeyContext(mu::composing::analysis::ChordAnalysisResult& result,
                                const std::vector<mu::composing::analysis::ChordAnalysisTone>& tones,
                                int keyFifths,
                                mu::composing::analysis::KeySigMode keyMode)
{
    using namespace mu::composing::analysis;

    const int ionianTonicPc = ionianTonicPcFromFifths(keyFifths);
    const int tonicPc = (ionianTonicPc + keyModeTonicOffset(keyMode)) % 12;
    const auto& scale = keyModeScaleIntervals(keyMode);

    result.function.keyTonicPc = tonicPc;
    result.function.keyMode = keyMode;
    result.function.degree = diatonicDegreeForRootPc(result.identity.rootPc, keyFifths, keyMode);

    bool diatonicToKey = (result.function.degree >= 0);
    if (diatonicToKey) {
        for (const auto& tone : tones) {
            const int pitchClass = tone.pitch % 12;
            bool inScale = false;
            for (int interval : scale) {
                if ((tonicPc + interval) % 12 == pitchClass) {
                    inScale = true;
                    break;
                }
            }
            if (!inScale) {
                diatonicToKey = false;
                break;
            }
        }
    }

    result.function.diatonicToKey = diatonicToKey;
}

std::optional<mu::composing::analysis::ChordAnalysisResult> inferSparseChordResult(
    const std::vector<mu::composing::analysis::ChordAnalysisTone>& tones,
    int keyFifths,
    mu::composing::analysis::KeySigMode keyMode)
{
    using namespace mu::composing::analysis;

    if (tones.empty()) {
        return std::nullopt;
    }

    const ChordAnalysisTone* bassTone = bassToneFromTones(tones);
    if (!bassTone) {
        bassTone = &tones.front();
        for (const auto& tone : tones) {
            if (tone.pitch < bassTone->pitch) {
                bassTone = &tone;
            }
        }
    }

    bool seenPitchClasses[12] = {};
    std::vector<int> pitchClasses;
    pitchClasses.reserve(tones.size());
    for (const auto& tone : tones) {
        const int pitchClass = tone.pitch % 12;
        if (!seenPitchClasses[pitchClass]) {
            seenPitchClasses[pitchClass] = true;
            pitchClasses.push_back(pitchClass);
        }
    }

    if (pitchClasses.empty()) {
        return std::nullopt;
    }

    ChordAnalysisResult inferred;
    inferred.identity.rootPc = bassTone->pitch % 12;
    inferred.identity.bassPc = bassTone->pitch % 12;
    inferred.identity.bassTpc = bassTone->tpc;
    inferred.identity.score = 0.0;

    if (pitchClasses.size() == 1) {
        inferred.identity.quality = ChordQuality::Unknown;
        applySparseChordKeyContext(inferred, tones, keyFifths, keyMode);
        return inferred;
    }

    const int bassPitchClass = bassTone->pitch % 12;
    for (int pitchClass : pitchClasses) {
        if (pitchClass == bassPitchClass) {
            continue;
        }

        const int intervalAboveBass = (pitchClass - bassPitchClass + 12) % 12;
        if (intervalAboveBass == 3 || intervalAboveBass == 4) {
            inferred.identity.quality = (intervalAboveBass == 3) ? ChordQuality::Minor : ChordQuality::Major;
            applySparseChordKeyContext(inferred, tones, keyFifths, keyMode);
            return inferred;
        }
    }

    for (int pitchClass : pitchClasses) {
        if (pitchClass == bassPitchClass) {
            continue;
        }

        if ((pitchClass - bassPitchClass + 12) % 12 != 7) {
            continue;
        }

        inferred.identity.quality = ChordQuality::Unknown;
        applySparseChordKeyContext(inferred, tones, keyFifths, keyMode);
        return inferred;
    }

    return std::nullopt;
}

mu::engraving::staff_idx_t resolveAnalysisReferenceStaff(const mu::engraving::Score* sc,
                                                         const mu::engraving::Fraction& tick,
                                                         size_t preferredStaffIdx,
                                                         const std::set<size_t>& excludeStaves)
{
    using namespace mu::engraving;

    staff_idx_t refStaff = static_cast<staff_idx_t>(preferredStaffIdx);
    if (preferredStaffIdx >= sc->nstaves()
        || excludeStaves.count(preferredStaffIdx)
        || !staffIsEligible(sc, preferredStaffIdx, tick)) {
        refStaff = 0;
        for (size_t si = 0; si < sc->nstaves(); ++si) {
            if (!excludeStaves.count(si) && staffIsEligible(sc, si, tick)) {
                refStaff = static_cast<staff_idx_t>(si);
                break;
            }
        }
    }

    return refStaff;
}

struct RegionalContextSnapshot {
    mu::notation::NoteHarmonicContext context;
    std::string symbol;
    std::string roman;
    std::string nashville;
    bool valid = false;
};

// Locate the region containing `tick` in an already-computed AnalyzedSection and
// populate a NoteHarmonicContext from it.  Returns false (leaving outContext
// untouched) when the section is empty or no region matches.
//
// Stage 3.1b: factored out of analyzeNoteHarmonicContextRegionallyInWindow so the
// SAME construction serves both the expanding-window path (per-iteration section)
// and the decode-once whole-score cache path (one cached section).  This isolates
// the answer-delta to exactly one variable — which section is passed — and
// guarantees that when the window section and the whole-score section agree on the
// matched region, the produced context is byte-identical.
bool buildRegionalContextFromSection(
    const mu::engraving::Fraction& tick,
    const mu::composing::analysis::AnalyzedSection& section,
    mu::notation::NoteHarmonicContext& outContext)
{
    // Phase 3c: consume AnalyzedSection.  The cruft path (display-context
    // collectRegionTones + findTemporalContext + second analyzeChord +
    // tie-break prepend) is gone — see docs/divergence_d_recon.md for the
    // archaeology.  chordResults[0] now comes from the per-region winner,
    // chordResults[1..] from the canonical alternatives the per-region
    // analyzeChord produced (and previously discarded).
    if (section.regions.empty()) {
        return false;
    }

    const int noteTick = tick.ticks();
    const auto& regions = section.regions;
    auto it = std::find_if(regions.begin(), regions.end(), [noteTick](const auto& region) {
        return region.startTick <= noteTick && noteTick < region.endTick;
    });
    if (it == regions.end()) {
        const auto nextRegion = std::find_if(regions.begin(), regions.end(), [noteTick](const auto& region) {
            return noteTick < region.startTick;
        });

        if (nextRegion == regions.begin()) {
            it = nextRegion;
        } else if (nextRegion == regions.end()) {
            it = std::prev(regions.end());
        } else {
            // When the tick sits exactly at the end of the preceding region it
            // belongs to the next harmonic period — prefer the forward region.
            auto prev = std::prev(nextRegion);
            it = (prev->endTick == noteTick) ? nextRegion : prev;
        }
    }
    if (it == regions.end()) {
        return false;
    }

    outContext.keyFifths = it->keyModeResult.keySignatureFifths;
    outContext.keyMode = it->keyModeResult.mode;
    outContext.keyConfidence = it->keyModeResult.normalizedConfidence;
    outContext.temporalExtensions = it->temporalExtensions;

    // Populate enclosingKeyArea from the matched region's keyAreaId.
    // P4 fallback leaves this nullopt — graceful degradation per recon Q3.
    const int kaId = it->keyAreaId;
    if (kaId >= 0 && kaId < static_cast<int>(section.keyAreas.size())) {
        outContext.enclosingKeyArea = section.keyAreas[kaId];
    }

    const int ionianPc = mu::composing::analysis::ionianTonicPcFromFifths(outContext.keyFifths);
    const int tonicPc = (ionianPc + mu::composing::analysis::keyModeTonicOffset(outContext.keyMode)) % 12;
    auto applyRegionalKeyContext = [tonicPc, &outContext](mu::composing::analysis::ChordAnalysisResult& result) {
        result.function.keyTonicPc = tonicPc;
        result.function.keyMode = outContext.keyMode;
    };

    outContext.chordResults.reserve(1 + it->alternatives.size());
    outContext.chordResults.push_back(it->chordResult);
    // Bridge/display view: carry ALL alternatives uncapped (FQ-6 explicit
    // per-consumer projection over the one carry; cap = carry size).
    mu::composing::analysis::appendCappedAlternatives(
        outContext.chordResults, it->alternatives, it->alternatives.size());
    for (auto& result : outContext.chordResults) {
        applyRegionalKeyContext(result);
    }

    return true;
}

// Build the AnalyzedSection for one window [windowStartTick, windowEndTick).
// This is the expensive unit — Pass-0 (analyzeHarmonicRhythm) + analyzeSection —
// that the bounded-window cache memoizes.  It is a PURE function of (score content,
// window bounds, excludeStaves), which is exactly why memoizing it cannot change any
// answer (§ below).
mu::composing::analysis::AnalyzedSection buildWindowSection(
    const mu::engraving::Score* sc,
    const std::set<size_t>& excludeStaves,
    const mu::engraving::Fraction& windowStartTick,
    const mu::engraving::Fraction& windowEndTick)
{
    const auto rawRegions = mu::notation::analyzeHarmonicRhythm(
        sc, windowStartTick, windowEndTick, excludeStaves,
        mu::notation::HarmonicRegionGranularity::Smoothed);
    return mu::composing::analysis::analyzeSection(sc, windowStartTick, windowEndTick,
                                                   excludeStaves, rawRegions);
}

// ── Bounded-window decode cache (Stage 3.1b, Q1 re-decided 2026-06-12) ────────
//
// Q1 RE-DECIDED on evidence: the originally-ratified whole-score decode was SHELVED
// because its premise (whole-score context is better) was falsified by the 3.1b
// answer-delta (32–40% tick delta on contrapuntal scores; combined DCML verdict
// 59/41 in the WINDOW path's favour; Mozart 35/65 against whole-score —
// docs/p3_granularity_ab_3_1b.md). This cache instead MEMOIZES the expensive
// per-window section build, leaving the P3 expanding-window algorithm — and every
// per-tick answer — BYTE-IDENTICAL to today.
//
// Byte-identity argument: P3 (analyzeHarmonicContextRegionallyAtTick) is unchanged.
// Its only expensive step, buildWindowSection(score, ws, we, exclude), is a pure
// function of its inputs under a fixed score; memoizing a pure function returns the
// same value it would have computed. The convergence loop, region matching, symbol
// formatting, and P4 fallback are untouched. Hence: zero answer-delta, snapshots
// 11/11 with NO golden refresh.
//
// Key: (windowStartTick, windowEndTick) under a (score, change-token, excludeStaves)
// guard. The change token is the engraving undo-stack currentIndex() — a
// const-reachable size_t that advances on every undoable edit (undo.h:289).
//
// MRU size = kMaxWindowEntries (16). Justification: a status-bar query for a click
// in measure m expands through windows [m−1,m+1], [m−2,m+2], … (usually converging in
// 1–2 steps). Clicks cluster on a few adjacent measures; 16 window-sections cover the
// hot set of ~8–16 recently-touched windows. Each section is a few-measure slice
// (KB–tens of KB); 16 is well under a megabyte. The cross-measure warm win the
// whole-score variant offered is deliberately forfeited — that is the accepted cost
// of byte-identity (the warm win is now LOCAL re-clicks, not a full re-sweep).
//
// Conservative invalidation (MVP, as for the whole-score variant): ANY change to the
// (score, token, excludeStaves) guard flushes the WHOLE window cache. Cheap because
// the token compare is O(1); bounded incremental re-decode remains a documented
// follow-up. Single-threaded (no mutex — UI thread only).
//
// Pointer-reuse safety (the §R4 hazard, CLOSED): the guard keys on a raw `Score*`,
// which the allocator can reuse for a DIFFERENT score after the cached one is freed
// (same address + same fresh undo-token = a potential silent false-hit). There is no
// per-lifetime Score id and no Score-destruction channel in engraving, so this is
// closed by a LIFECYCLE FLUSH: `Notation::setScore()` calls clearHarmonicDecodeCache()
// on every score install. The cache only ever holds the score of a clicked note —
// always a score currently installed in a Notation — and that install necessarily
// precedes any query of it, so the stale entry is dropped before a reused-address
// score can be queried. (Test/batch paths use ScoreRW without a Notation; they
// clear the cache explicitly. See notationdecodecache_tests.)
struct WindowDecodeCache {
    struct Entry {
        int windowStartTick = 0;
        int windowEndTick = 0;
        mu::composing::analysis::AnalyzedSection section;
    };

    const mu::engraving::Score* score = nullptr;
    size_t changeToken = 0;
    std::set<size_t> excludeStaves;
    std::vector<Entry> entries;   // MRU: entries.back() == most recently used
    bool valid = false;
    size_t buildCount = 0;        // diagnostics: number of cold window builds this process

    static constexpr size_t kMaxWindowEntries = 16;
};

WindowDecodeCache g_windowCache;

// Returns the change-detection token for `sc`, or std::nullopt when the score has
// no reachable undo stack (in which case the cache must NOT be trusted — we rebuild
// every query rather than risk a stale label; no caching, no regression).
std::optional<size_t> scoreChangeToken(const mu::engraving::Score* sc)
{
    if (const mu::engraving::UndoStack* stack = sc->undoStack()) {
        return stack->currentIndex();
    }
    return std::nullopt;
}

// Memoized buildWindowSection: returns the section for (sc, exclude, ws, we), serving
// from the MRU cache on a hit. When the score has no undo token the cache is left
// invalid and every call rebuilds fresh (no caching, no staleness risk).
const mu::composing::analysis::AnalyzedSection& cachedWindowSection(
    const mu::engraving::Score* sc,
    const std::set<size_t>& excludeStaves,
    const mu::engraving::Fraction& windowStartTick,
    const mu::engraving::Fraction& windowEndTick)
{
    const std::optional<size_t> token = scoreChangeToken(sc);

    // Guard mismatch (different score / edited / different exclude set) → flush.
    if (!g_windowCache.valid
        || !token.has_value()
        || g_windowCache.score != sc
        || g_windowCache.changeToken != *token
        || g_windowCache.excludeStaves != excludeStaves) {
        g_windowCache.entries.clear();
        g_windowCache.score = sc;
        g_windowCache.changeToken = token.value_or(0);
        g_windowCache.excludeStaves = excludeStaves;
        g_windowCache.valid = token.has_value();
    }

    const int ws = windowStartTick.ticks();
    const int we = windowEndTick.ticks();

    if (g_windowCache.valid) {
        for (size_t i = 0; i < g_windowCache.entries.size(); ++i) {
            if (g_windowCache.entries[i].windowStartTick == ws
                && g_windowCache.entries[i].windowEndTick == we) {
                // Promote to MRU back, return.
                if (i != g_windowCache.entries.size() - 1) {
                    std::rotate(g_windowCache.entries.begin() + i,
                                g_windowCache.entries.begin() + i + 1,
                                g_windowCache.entries.end());
                }
                return g_windowCache.entries.back().section;
            }
        }
    }

    // Miss: build (the expensive step), cache (when the token is meaningful).
    WindowDecodeCache::Entry entry;
    entry.windowStartTick = ws;
    entry.windowEndTick = we;
    entry.section = buildWindowSection(sc, excludeStaves, windowStartTick, windowEndTick);
    ++g_windowCache.buildCount;

    if (!g_windowCache.valid) {
        // No usable token: hold a single scratch entry but never trust it for a hit.
        g_windowCache.entries.clear();
        g_windowCache.entries.push_back(std::move(entry));
        return g_windowCache.entries.back().section;
    }

    if (g_windowCache.entries.size() >= WindowDecodeCache::kMaxWindowEntries) {
        g_windowCache.entries.erase(g_windowCache.entries.begin());   // evict LRU (front)
    }
    g_windowCache.entries.push_back(std::move(entry));
    return g_windowCache.entries.back().section;
}

// Per-window P3 step. `useCache=false` bypasses the memoization entirely (always a
// fresh build) — the uncached reference for the byte-identity A/B (report §R2).
RegionalContextSnapshot analyzeNoteHarmonicContextRegionallyInWindow(
    const mu::engraving::Score* sc,
    const mu::engraving::Fraction& tick,
    const mu::engraving::Segment* /*seg — unused after Phase 3c*/,
    const std::set<size_t>& excludeStaves,
    const mu::engraving::Fraction& windowStartTick,
    const mu::engraving::Fraction& windowEndTick,
    bool useCache)
{
    RegionalContextSnapshot snapshot;

    const mu::composing::analysis::AnalyzedSection localSection =
        useCache ? mu::composing::analysis::AnalyzedSection{}
                 : buildWindowSection(sc, excludeStaves, windowStartTick, windowEndTick);
    const mu::composing::analysis::AnalyzedSection& section =
        useCache ? cachedWindowSection(sc, excludeStaves, windowStartTick, windowEndTick)
                 : localSection;

    if (!buildRegionalContextFromSection(tick, section, snapshot.context)) {
        return snapshot;
    }

    const mu::composing::analysis::ChordSymbolFormatter::Options fmtOpts{ scoreNoteSpelling(sc) };
    snapshot.symbol = mu::composing::analysis::ChordSymbolFormatter::formatSymbol(snapshot.context.chordResults.front(),
                                                                                  snapshot.context.keyFifths, fmtOpts);
    snapshot.roman = mu::composing::analysis::ChordSymbolFormatter::formatRomanNumeral(snapshot.context.chordResults.front());
    snapshot.nashville = mu::composing::analysis::ChordSymbolFormatter::formatNashvilleNumber(snapshot.context.chordResults.front(),
                                                                                              snapshot.context.keyFifths);
    snapshot.valid = true;
    return snapshot;
}

bool regionalSnapshotsMatch(const RegionalContextSnapshot& lhs,
                            const RegionalContextSnapshot& rhs)
{
    if (!lhs.valid || !rhs.valid) {
        return false;
    }

    return lhs.context.keyFifths == rhs.context.keyFifths
           && lhs.context.keyMode == rhs.context.keyMode
           && lhs.symbol == rhs.symbol
           && lhs.roman == rhs.roman
           && lhs.nashville == rhs.nashville;
}

mu::notation::NoteHarmonicContext analyzeHarmonicContextRegionallyAtTick(
    const mu::engraving::Score* sc,
    const mu::engraving::Fraction& tick,
    const mu::engraving::Segment* seg,
    const std::set<size_t>& excludeStaves,
    bool useCache)
{
    using namespace mu::engraving;

    const Measure* currentMeasure = sc->tick2measure(tick);
    if (!currentMeasure) {
        return {};
    }

    const Measure* windowStartMeasure = currentMeasure;
    for (int i = 0; i < kInitialRegionalLookBehindMeasures; ++i) {
        if (const Measure* previousMeasure = windowStartMeasure->prevMeasure()) {
            windowStartMeasure = previousMeasure;
        }
    }

    const Measure* windowEndMeasure = currentMeasure;
    for (int i = 0; i < kInitialRegionalLookAheadMeasures; ++i) {
        if (const Measure* nextMeasure = windowEndMeasure->nextMeasure()) {
            windowEndMeasure = nextMeasure;
        }
    }

    RegionalContextSnapshot previousSnapshot;
    RegionalContextSnapshot currentSnapshot;

    for (int expansionStep = 0; expansionStep <= kMaxRegionalExpansionSteps; ++expansionStep) {
        currentSnapshot = analyzeNoteHarmonicContextRegionallyInWindow(sc,
                                                                       tick,
                                                                       seg,
                                                                       excludeStaves,
                                                                       windowStartMeasure->tick(),
                                                                       windowEndMeasure->endTick(),
                                                                       useCache);
        if (currentSnapshot.valid && regionalSnapshotsMatch(previousSnapshot, currentSnapshot)) {
            return currentSnapshot.context;
        }
        previousSnapshot = currentSnapshot;

        const Measure* nextStartMeasure = windowStartMeasure->prevMeasure();
        const Measure* nextEndMeasure = windowEndMeasure->nextMeasure();
        if (!nextStartMeasure && !nextEndMeasure) {
            break;
        }
        if (nextStartMeasure) {
            windowStartMeasure = nextStartMeasure;
        }
        if (nextEndMeasure) {
            windowEndMeasure = nextEndMeasure;
        }
    }

    return previousSnapshot.context;
}

}

namespace mu::notation {

// The record-arm note-seam builder (notation output-surface contract §1 seam 2): the note seam is a
// VIEW into the whole-score joint notation record (noteView) — NOT a second computation (#6). Fills
// NoteHarmonicContext from the record's published facts via the SHARED per-segment mapping
// (regionFromRecordSegment -> chordResultFromRecordSegment for chordResults[0] + recordAlternatives for
// [1..], content-score ranked). keyConfidence carries the RAW §3.3 key-axis gap (nats), NO [0,1] remap.
// An out-of-span tick -> an EMPTY context (no chordResults; the record IS the surface, A2 — there is no
// P4 fallback on this arm). Pedal suspends (chordResultFromRecordSegment leaves isPedalPoint false;
// OI-194); temporalExtensions stays default (audited: no in-tree reader); enclosingKeyArea stays nullopt
// (the single-segment note view carries no section key-area grouping — the graceful-degradation default).
// Declared in notationcomposingbridge.h so that region tuning (notationtuningbridge.cpp,
// noteContextFromHeldRecord) reads a record it already holds through this one lookup (OI-400).
NoteHarmonicContext buildNoteContextFromRecord(
    const mu::composing::analysis::joint::NotationRecord& rec,
    const mu::engraving::Fraction& tick)
{
    namespace an = mu::composing::analysis;
    NoteHarmonicContext ctx;

    const an::joint::NoteView nv = an::joint::noteView(rec, tick.ticks());
    if (!nv.found || !nv.segment) {
        return ctx;                                        // outside the analyzed span — no reading (A2)
    }

    an::joint::ChordCache cache;
    const int referenceFifths = rec.sigFifths.value_or(0);
    const an::AnalyzedRegion region =
        an::regionFromRecordSegment(*nv.segment, nv.slice, referenceFifths, cache);

    ctx.keyFifths     = region.keyModeResult.keySignatureFifths;
    ctx.keyMode       = region.keyModeResult.mode;
    ctx.keyConfidence = region.keyModeResult.normalizedConfidence;   // RAW §3.3 key-axis gap (nats)
    ctx.wasRegional   = true;                                        // the record arm is the regional answer

    ctx.chordResults.reserve(1 + region.alternatives.size());
    ctx.chordResults.push_back(region.chordResult);                  // committed reading first
    for (const auto& alt : region.alternatives) {                    // then §3.3 chord-axis, score desc
        ctx.chordResults.push_back(alt);
    }
    return ctx;
}

} // namespace mu::notation

namespace {

// ── The note seam's record cache (OI-387; the fix plan's run 1, piece P2) ─────────────────────────────
//
// The record arm of analyzeHarmonicContextAtTick is a view into the whole-score joint notation record, and
// producing that record is a whole-score decode. The context menu and "Tune as" each query the seam, so
// before this cache every query paid one decode. (The status bar no longer does: harmonicAnnotation
// analyzes the note's passage and stores nothing.) The cache holds ONE record and
// serves it to every query on the same score state: one decode per score edit, not one per query. It
// changes no answer: the record is a function of the score's content and the excluded staves only
// (produceNotationRecord and buildAdapterFacts read no preference; the stem passed here is always empty),
// so a served record is the record a fresh produce would return.
//
// What a record is served for: the same Score*, the same changes channel (identity below), the same
// excluded staves, the same Concert Pitch state, and no score change since it was produced.
//  * EVERY EDIT, UNDO AND REDO drops the record. The cache subscribes to Score::changesChannel(), which is
//    the master score's channel (an excerpt's Score::changesChannel() forwards to it, score.cpp). That
//    channel is sent by Score::endCmd() for every committed command that is not empty, and by
//    Score::undoRedo() after every undo and every redo (cmd.cpp); Score::undoRedo() is the path
//    NotationUndoStack::undo / redo / undoRedoToIndex take (notationundostack.cpp). A command rolled back or
//    left empty sends nothing and leaves the score as it was. A sender and a subscriber on one thread are
//    called synchronously (kors ChannelImpl::sendAuto); edits and queries both run on the UI thread.
//    UndoStack::currentIndex() is NOT used: it returns to an earlier value after an undo then a new edit.
//  * BYPASSED while a command is open (UndoStack::hasActiveCommand(); region tuning with split-and-slur
//    edits inside one): those edits are sent only at endCmd, so a query inside the command produces fresh
//    and stores nothing. Also bypassed when the score has no undo stack.
//  * NEVER SERVED ACROSS SCORES: the cache keeps a copy of the channel it subscribed to, which keeps that
//    channel's shared state alive, so a score made after the cached one is freed has a channel whose key
//    (kors Channel::key(), the address of that shared state) differs from the held one, even when the
//    new score reuses the freed Score* address. clearHarmonicDecodeCache() (called by Notation::setScore)
//    and clearHarmonicDecodeCacheForTesting() also drop the record and the subscription.
//  * A FAILED PRODUCE IS NEVER CACHED (the caller returns an empty context, as before).
//  * Concert Pitch is in the key as well, though changing it is itself an undoable command that is sent.
// Limit, the same as the bounded-window cache's: an edit made with no command open, which
// UndoStack::pushAndPerform performs directly ("this can happen for layout() outside of a command
// (load)", undo.cpp), or with the undo stack locked and no command open (MasterNotation::setupNewScore, on
// a new score), is sent on no channel, and a record held from before it is served until the next
// notification or flush.
// Single-threaded (UI thread), like the bounded-window cache. Made once and never destroyed, so no
// static destructor runs against the async library's own statics at exit.
struct NoteSeamRecordCache : public muse::async::Asyncable {
    std::shared_ptr<const mu::composing::analysis::joint::NotationRecord> record;   // null: nothing served
    const mu::engraving::Score* score = nullptr;
    std::optional<muse::async::Channel<mu::engraving::ScoreChanges> > channel;      // subscribed, held
    std::set<size_t> excludeStaves;
    bool concertPitch = false;

    // Forget the record and the score, and leave the channel.
    void drop()
    {
        record.reset();
        score = nullptr;
        excludeStaves.clear();
        concertPitch = false;
        if (channel) {
            channel->disconnect(this);
            channel.reset();
        }
    }
};

NoteSeamRecordCache& noteSeamRecordCache()
{
    static NoteSeamRecordCache* cache = new NoteSeamRecordCache();   // never destroyed (see above)
    return *cache;
}

// The record the note seam reads for `score`: served from the cache when its key holds, else produced
// (and stored unless a command is open). Null when the produce fails.
std::shared_ptr<const mu::composing::analysis::joint::NotationRecord> noteSeamRecord(
    const mu::engraving::Score* score,
    const std::set<size_t>& excludeStaves)
{
    namespace joint = mu::composing::analysis::joint;

    auto produceFresh = [&]() -> std::shared_ptr<const joint::NotationRecord> {
        joint::NotationRecordResult res = joint::produceNotationRecord(score, std::string(),
            joint::AnalysisSpan::wholeScore(), excludeStaves);
        if (!res.ok) {
            return nullptr;
        }
        return std::make_shared<const joint::NotationRecord>(std::move(res.record));
    };

    const mu::engraving::UndoStack* stack = score->undoStack();
    if (!stack || stack->hasActiveCommand()) {
        return produceFresh();                             // bypass: produce, store nothing
    }

    NoteSeamRecordCache& cache = noteSeamRecordCache();
    const muse::async::Channel<mu::engraving::ScoreChanges> scoreChannel = score->changesChannel();
    const bool concertPitch = score->style().styleB(mu::engraving::Sid::concertPitch);
    if (cache.record
        && cache.score == score
        && cache.channel && cache.channel->key() == scoreChannel.key()
        && cache.excludeStaves == excludeStaves
        && cache.concertPitch == concertPitch) {
        return cache.record;                               // hit
    }

    cache.drop();
    std::shared_ptr<const joint::NotationRecord> fresh = produceFresh();
    if (!fresh) {
        return nullptr;                                    // a failed produce is never cached
    }
    cache.record = fresh;
    cache.score = score;
    cache.excludeStaves = excludeStaves;
    cache.concertPitch = concertPitch;
    cache.channel = scoreChannel;
    cache.channel->onReceive(&cache, [&cache](const mu::engraving::ScoreChanges&) {
        cache.record.reset();                              // any edit, undo or redo: produce again next time
    });
    return fresh;
}

}

// ── Tick-local (P4) path ─────────────────────────────────────────────────────

namespace mu::notation {

NoteHarmonicContext analyzeHarmonicContextLocallyAtTick(
    const mu::engraving::Score* sc,
    const mu::engraving::Fraction& tick,
    const mu::engraving::Segment* seg,
    size_t refStaff,
    const std::set<size_t>& excludeStaves)
{
    using namespace mu::engraving;

    NoteHarmonicContext context;

    std::vector<SoundingNote> sounding;
    collectSoundingAt(sc, seg, excludeStaves, sounding);
    if (sounding.empty()) {
        return context;
    }

    resolveKeyAndMode(sc, tick, static_cast<staff_idx_t>(refStaff), excludeStaves,
                      context.keyFifths, context.keyMode, context.keyConfidence);

    int currentBassPc = -1;
    int lowestPitch = std::numeric_limits<int>::max();
    for (const SoundingNote& soundingNote : sounding) {
        lowestPitch = std::min(lowestPitch, soundingNote.ppitch);
    }
    if (lowestPitch != std::numeric_limits<int>::max()) {
        currentBassPc = lowestPitch % 12;
    }

    mu::composing::analysis::ChordTemporalContext temporalCtx
        = findTemporalContext(sc, seg, excludeStaves, context.keyFifths, context.keyMode, currentBassPc);

    const auto analysisTones = buildTones(sounding);
    auto bridgeAnalyzer = mu::composing::analysis::ChordAnalyzerFactory::create();
    mu::composing::analysis::PostScoringGateContext bridgeGateCtx;
    context.chordResults = bridgeAnalyzer->analyzeChord(analysisTones,
                                                       context.keyFifths,
                                                       context.keyMode,
                                                       &temporalCtx,
                                                       mu::composing::analysis::kDefaultChordAnalyzerPreferences,
                                                       &bridgeGateCtx);
    if (!context.chordResults.empty()) {
        mu::composing::analysis::applyIter8691Pedal(
            context.chordResults,
            bridgeGateCtx,
            &temporalCtx,
            mu::composing::analysis::kDefaultChordAnalyzerPreferences);
        mu::composing::analysis::applyPostScoringGates(
            context.chordResults,
            mu::composing::analysis::kDefaultChordAnalyzerPreferences,
            &temporalCtx,
            bridgeGateCtx);
    }
    if (context.chordResults.empty()) {
        if (auto sparseResult = inferSparseChordResult(analysisTones,
                                                       context.keyFifths,
                                                       context.keyMode)) {
            context.chordResults.push_back(*sparseResult);
        }
    }
    for (auto& result : context.chordResults) {
        mu::notation::internal::refineSparseChordQualityFromKeyContext(result,
                                                                       analysisTones,
                                                                       context.keyFifths,
                                                                       context.keyMode);
    }
    return context;
}

} // namespace mu::notation

// ── harmonicAnnotation ──────────────────────────────────────────────────────

namespace mu::notation {

// Stage 3.1b — the P3 path of the context menu, "Tune as" and the harmony writes (the status bar takes it only with
// the joint notation record off: harmonicAnnotation, below), UNCHANGED in behaviour from
// pre-3.1b: an expanding ±measure window that converges to a stable reading. The
// only change is that its single expensive step (buildWindowSection = Pass-0 +
// analyzeSection over the window) is now MEMOIZED by the bounded-window cache
// (cachedWindowSection), so the answer at every tick is byte-identical while warm
// re-queries on already-seen windows skip the re-analysis. (Q1 re-decided 2026-06-12:
// the whole-score variant was shelved — docs/p3_granularity_ab_3_1b.md.)
NoteHarmonicContext analyzeHarmonicContextAtTick(const mu::engraving::Score* score,
                                                 const mu::engraving::Fraction& tick,
                                                 size_t preferredStaffIdx,
                                                 const std::set<size_t>& excludeStaves)
{
    using namespace mu::engraving;

    if (!score) {
        return {};
    }

    const Segment* seg = score->tick2segment(tick, true, SegmentType::ChordRest);
    if (!seg) {
        return {};
    }

    // Record arm (default ON, useJointNotationRecord — the production notation analysis since the
    // user-ratified notation switch of 2026-07-27): the note seam is a VIEW into the whole-score
    // joint notation record (contract §1 seam 2), NOT the legacy Pass-0 / expanding-window path. Take
    // the record and look up `tick`. The bounded-window decode cache is not used on this arm; the record
    // comes from the note seam's record cache (noteSeamRecord, OI-387): one whole-score produce per score
    // edit, served to every later query on the same score state, and a fresh produce on every query while
    // a command is open. A produce failure returns an EMPTY context and is not cached (no partial, no
    // legacy fallback — the record is the surface, A2/#13). Flag OFF -> the legacy path below runs
    // byte-identically.
    {
        static muse::GlobalInject<mu::composing::IComposingAnalysisConfiguration> config;
        const auto* prefs = config.get().get();
        if (prefs && prefs->useJointNotationRecord()) {
            // OI-204: the record's decode excludes the same chord-track staves the legacy note-seam
            // funnel below excludes from analysis input (arm-for-arm input parity).
            const std::shared_ptr<const mu::composing::analysis::joint::NotationRecord> rec =
                noteSeamRecord(score, excludeStaves);
            if (!rec) {
                return {};
            }
            return buildNoteContextFromRecord(*rec, tick);
        }
    }

    const staff_idx_t refStaff = resolveAnalysisReferenceStaff(score, tick, preferredStaffIdx, excludeStaves);

    NoteHarmonicContext regional = analyzeHarmonicContextRegionallyAtTick(score, tick, seg, excludeStaves,
                                                                          /*useCache=*/true);
    if (!regional.chordResults.empty()) {
        regional.wasRegional = true;
        return regional;
    }

    // P4 fallback (cold findTemporalContext, unchanged). Fires 0/2231 on the perf
    // corpus; the D-P4 "consume decoded path state" closure is rolled back to the
    // 2.4 documented-contract state (it depended on the shelved whole-score decode).
    NoteHarmonicContext local = analyzeHarmonicContextLocallyAtTick(score, tick, seg, refStaff, excludeStaves);
    local.wasRegional = false;
    return local;
}

// ── Stage 3.1b byte-identity A/B + cache instrumentation ─────────────────────
//
// NOT the production path. analyzeHarmonicContextAtTickUncachedForTesting runs the
// IDENTICAL expanding-window orchestrator with the window cache BYPASSED (every
// window section rebuilt fresh) — the "old/uncached" reference for the byte-identity
// A/B, which must show ZERO differing ticks vs the cached production path.
NoteHarmonicContext analyzeHarmonicContextAtTickUncachedForTesting(const mu::engraving::Score* score,
                                                                   const mu::engraving::Fraction& tick,
                                                                   size_t preferredStaffIdx,
                                                                   const std::set<size_t>& excludeStaves)
{
    using namespace mu::engraving;

    if (!score) {
        return {};
    }

    const Segment* seg = score->tick2segment(tick, true, SegmentType::ChordRest);
    if (!seg) {
        return {};
    }

    const staff_idx_t refStaff = resolveAnalysisReferenceStaff(score, tick, preferredStaffIdx, excludeStaves);

    NoteHarmonicContext regional = analyzeHarmonicContextRegionallyAtTick(score, tick, seg, excludeStaves,
                                                                          /*useCache=*/false);
    if (!regional.chordResults.empty()) {
        regional.wasRegional = true;
        return regional;
    }

    NoteHarmonicContext local = analyzeHarmonicContextLocallyAtTick(score, tick, seg, refStaff, excludeStaves);
    local.wasRegional = false;
    return local;
}

// Production lifecycle flush — called by Notation::setScore() on every score install
// to close the pointer-reuse hazard (see the cache comment above). Drops the whole
// cache but preserves the diagnostic buildCount (so tests can observe a rebuild).
// Also drops the note seam's record cache (noteSeamRecord) and its channel subscription.
void clearHarmonicDecodeCache()
{
    g_windowCache.score = nullptr;
    g_windowCache.changeToken = 0;
    g_windowCache.excludeStaves.clear();
    g_windowCache.entries.clear();
    g_windowCache.valid = false;
    // buildCount intentionally retained (diagnostic / test observability).
    noteSeamRecordCache().drop();
}

void clearHarmonicDecodeCacheForTesting()
{
    g_windowCache = WindowDecodeCache{};
    noteSeamRecordCache().drop();
}

size_t harmonicDecodeCacheBuildCountForTesting()
{
    return g_windowCache.buildCount;
}

// The status bar's reading of a selected note on the record arm: the record of the note's own passage. The
// selection is the ticks the note is written for, [its tick, its end); the music around it is added by the four
// bounded-span settings until the reading inside the selection settles. Never the whole-score record, and nothing
// is stored. A grace note has no written time of its own, so the chord it belongs to gives the end. A failed
// request, or a passage without a reading at the note's tick, gives an empty context.
static NoteHarmonicContext noteContextFromPassage(const Note* note,
                                                  const mu::composing::IComposingAnalysisConfiguration& prefs)
{
    namespace joint = mu::composing::analysis::joint;

    if (!note) {
        return {};
    }
    const Score* sc = note->score();
    const Chord* chord = note->chord();
    if (chord->isGrace()) {
        chord = toChord(chord->explicitParent());
    }
    const int startTick = note->tick().ticks();
    const int endTick = startTick + chord->actualTicks().ticks();

    const joint::BoundedSpanSettings settings {
        prefs.boundedSpanStopTest(), prefs.boundedSpanStepBars(), prefs.boundedSpanEmptyStep(),
        prefs.boundedSpanLimitBars()
    };
    const joint::BoundedSpanResult res = joint::produceBoundedNotationRecord(
        sc, std::string(), startTick, endTick, settings, chordTrackExcludeStaves(sc));
    return res.ok ? buildNoteContextFromRecord(res.record, note->tick()) : NoteHarmonicContext();
}

std::string harmonicAnnotation(const Note* note)
{
    static muse::GlobalInject<mu::composing::IComposingAnalysisConfiguration> config;
    const auto* prefs = config.get().get();
    if (!prefs) {
        return "";
    }

    // What the status bar shows, read BEFORE the analysis (OI-387, remedy 2: skip it when nothing is
    // shown). The key is shown only with showKeyModeInStatusBar; a chord line only for a format that is both
    // analyzed and shown, and only when at least one alternative may be shown (the loop below stops at
    // maxShown). With neither, every branch below returns "" whatever the reading is, so nothing is analyzed
    // and "" returned. The analysis reads none of these preferences, so reading them ahead of it changes no answer.
    const bool wantKey = prefs->showKeyModeInStatusBar();
    const bool wantSym = prefs->analyzeForChordSymbols() && prefs->showChordSymbolsInStatusBar();
    // Keep function labels paired with the shown chord analysis even when the key guess is tentative.
    const bool wantRoman = prefs->analyzeForChordFunction() && prefs->showRomanNumeralsInStatusBar();
    const bool wantNashville = prefs->analyzeForChordFunction() && prefs->showNashvilleNumbersInStatusBar();
    const int maxShown = prefs->analysisAlternatives();
    const bool wantChordLine = maxShown > 0 && (wantSym || wantRoman || wantNashville);
    if (!wantKey && !wantChordLine) {
        return "";
    }

    const NoteHarmonicContext context = prefs->useJointNotationRecord()
                                        ? noteContextFromPassage(note, *prefs)
                                        : analyzeNoteHarmonicContextDetails(note);
    const int keyFifths = context.keyFifths;
    const auto keyMode = context.keyMode;
    const auto& chordResults = context.chordResults;

    // Key/mode string (optional)
    std::string keyStr;
    if (wantKey) {
        using mu::composing::analysis::keyModeTonicName;
        using mu::composing::analysis::keyModeSuffix;
        keyStr = std::string(keyModeTonicName(keyFifths, keyMode)) + " " + keyModeSuffix(keyMode);
    }

    // If no chord-level analysis is requested, show only key/mode (no "in" prefix)
    if (!prefs->analyzeForChordSymbols() && !prefs->analyzeForChordFunction()) {
        return keyStr.empty() ? "" : "key: " + keyStr;
    }

    if (chordResults.empty()) {
        return keyStr.empty() ? "" : "key: " + keyStr;
    }

    // chordResults is sorted by analyzeChord's internal score descending;
    // [0] is the top-ranked candidate.  Trust the analyzer's ranking.
    // (Phase 3c-impl deleted the legacy prepend pattern; see docs/divergence_d_recon.md.)

    // The active display formats (wantSym, wantRoman, wantNashville) and maxShown are read above.
    const mu::composing::analysis::ChordSymbolFormatter::Options fmtOpts{ scoreNoteSpelling(note->score()) };
    int shown = 0;
    std::string candidates;
    std::set<std::string> seenKeys;

    for (const auto& result : chordResults) {
        if (shown >= maxShown) {
            break;
        }

        std::string sym, roman, nashville;
        if (wantSym) {
            sym = mu::composing::analysis::ChordSymbolFormatter::formatSymbol(result, keyFifths, fmtOpts);
        }
        if (wantRoman) {
            roman = mu::composing::analysis::ChordSymbolFormatter::formatRomanNumeral(result);
        }
        if (wantNashville) {
            nashville = mu::composing::analysis::ChordSymbolFormatter::formatNashvilleNumber(result, keyFifths);
        }

        if (sym.empty() && roman.empty() && nashville.empty()) {
            continue;
        }
        std::string key = sym + "|" + roman + "|" + nashville;
        if (!seenKeys.insert(key).second) {
            continue;
        }

        std::string entry;
        for (const std::string& part : { sym, roman, nashville }) {
            if (part.empty()) {
                continue;
            }
            if (!entry.empty()) {
                entry += " / ";
            }
            entry += part;
        }

        if (!entry.empty()) {
            char scoreBuf[16];
            std::snprintf(scoreBuf, sizeof(scoreBuf), " (%.2f)", result.identity.score);
            entry += scoreBuf;

            if (!candidates.empty()) {
                candidates += " | ";
            }
            candidates += entry;
            ++shown;
        }
    }

    if (candidates.empty()) {
        return keyStr.empty() ? "" : "key: " + keyStr;
    }

    const std::string headed = "Chord: " + candidates;

    // When the enclosing KeyArea differs from the per-region key, surface both:
    // the per-region analysis (what the analyzer saw locally) and the enclosing
    // structural area (what the gate determined for the broader context).
    std::string areaStr;
    if (context.enclosingKeyArea.has_value()) {
        const auto& ka = *context.enclosingKeyArea;
        if (ka.keyFifths != keyFifths || ka.mode != keyMode) {
            using mu::composing::analysis::keyModeTonicName;
            using mu::composing::analysis::keyModeSuffix;
            areaStr = std::string(keyModeTonicName(ka.keyFifths, ka.mode))
                      + " " + keyModeSuffix(ka.mode);
        }
    }

    if (!keyStr.empty() && !areaStr.empty()) {
        return headed + " in key: " + keyStr + " (in area: " + areaStr + ")";
    }
    if (!keyStr.empty()) {
        return headed + " in key: " + keyStr;
    }
    if (!areaStr.empty()) {
        return headed + " (in area: " + areaStr + ")";
    }
    return headed;
}

} // namespace mu::notation

// ── analyzeNoteHarmonicContext ────────────────────────────────────────────────

namespace mu::notation {

NoteHarmonicContext analyzeNoteHarmonicContextDetails(const mu::engraving::Note* note)
{
    using namespace mu::engraving;

    NoteHarmonicContext emptyContext;

    if (!note) {
        return emptyContext;
    }

    const Score* sc = note->score();
    const Fraction tick = note->tick();

    std::set<size_t> excludeStaves = chordTrackExcludeStaves(sc);

    return analyzeHarmonicContextAtTick(sc, tick, static_cast<size_t>(note->staffIdx()), excludeStaves);
}

NoteHarmonicContext analyzeRestHarmonicContextDetails(const mu::engraving::Rest* rest)
{
    if (!rest) {
        return {};
    }

    const Score* sc = rest->score();
    if (!sc) {
        return {};
    }

    std::set<size_t> excludeStaves = chordTrackExcludeStaves(sc);

    return analyzeHarmonicContextAtTick(sc, rest->tick(), static_cast<size_t>(rest->staffIdx()), excludeStaves);
}

std::vector<mu::composing::analysis::ChordAnalysisResult>
analyzeNoteHarmonicContext(const mu::engraving::Note* note,
                           int& outKeyFifths,
                           mu::composing::analysis::KeySigMode& outKeyMode)
{
    const NoteHarmonicContext context = analyzeNoteHarmonicContextDetails(note);
    outKeyFifths = context.keyFifths;
    outKeyMode = context.keyMode;
    return context.chordResults;
}

} // namespace mu::notation

// ── formatChordResultForStatusBar / chordTrackExcludeStaves ──────────────────

namespace mu::notation {

FormattedChordResult formatChordResultForStatusBar(
    const mu::engraving::Score* sc,
    const mu::composing::analysis::ChordAnalysisResult& result,
    int keyFifths)
{
    const mu::composing::analysis::ChordSymbolFormatter::Options fmtOpts{ scoreNoteSpelling(sc) };
    return FormattedChordResult{
        mu::composing::analysis::ChordSymbolFormatter::formatSymbol(result, keyFifths, fmtOpts),
        mu::composing::analysis::ChordSymbolFormatter::formatRomanNumeral(result),
        mu::composing::analysis::ChordSymbolFormatter::formatNashvilleNumber(result, keyFifths)
    };
}

std::set<size_t> chordTrackExcludeStaves(const mu::engraving::Score* sc)
{
    return mu::notation::internal::chordTrackExcludeStaves(sc);
}

} // namespace mu::notation

// ── addHarmonicAnnotationsToSelection ────────────────────────────────────────

namespace mu::notation {

namespace {

// Phase 3b: emitter-side options for emitHarmonicAnnotations.  Defaults
// reproduce the pre-refactor addHarmonicAnnotationsToSelection behaviour
// — most importantly the 0.5-beat divergence-C duration gate.
//
// Kept anonymous-namespace-internal: the only caller today is the wrapper
// addHarmonicAnnotationsToSelection below.  Phase 4+ may promote to the
// public bridge header if a second caller appears.
struct EmitAnnotationOptions {
    /// Regions shorter than this are silently dropped (divergence C).
    /// Default Fraction(1, 2) = 0.5 beats matches the pre-Phase-3b default
    /// preference and the snapshot baseline.  Phase 3b ships an observation
    /// report (docs/divergence_c_observation.md) summarising the corpus
    /// regions affected by this gate; resolution is a follow-up decision.
    mu::engraving::Fraction minimumDisplayDurationBeats = mu::engraving::Fraction(1, 2);

    /// Selection upper bound in ticks (exclusive).  Regions whose startTick
    /// is below this are emitted; later regions are read-only lookahead used
    /// only by cadence / pivot detection.
    int selectionEndTick = 0;

    /// Output staves resolved by the wrapper using the chord-track-priority
    /// rule.  Empty = nothing to emit.
    std::vector<mu::engraving::staff_idx_t> writeStaves;

    bool writeChordSymbols = false;
    bool writeRomanNumerals = false;
    bool writeNashvilleNumbers = false;
};

// `record` (default nullptr) selects the RECORD path: when non-null, the per-region chord-symbol /
// Roman strings are the record's DERIVED FACTS (jointRender form — §5.6 formatter continuity, #6),
// looked up by the region's start tick, instead of the legacy ChordSymbolFormatter. Every other
// concern (the key-area brackets, cadence/pivot detection, the min-duration gate, the per-staff write)
// is identical — it runs on the record-derived AnalyzedSection. When nullptr the legacy path runs
// byte-identically.
void emitHarmonicAnnotations(mu::engraving::Score* score,
                             const mu::composing::analysis::AnalyzedSection& section,
                             const EmitAnnotationOptions& options,
                             const mu::composing::analysis::joint::NotationRecord* record = nullptr)
{
    using namespace mu::engraving;
    using mu::composing::analysis::AnalyzedRegion;
    using mu::composing::analysis::KeyArea;
    using mu::composing::analysis::KeySigMode;
    using mu::composing::analysis::ChordQuality;
    using mu::composing::analysis::ionianTonicPcFromFifths;
    using mu::composing::analysis::keyModeTonicOffset;
    using mu::composing::analysis::keyModeTonicName;
    using mu::composing::analysis::keyModeSuffix;
    using mu::composing::analysis::PivotLabel;

    if (!score || section.regions.empty() || options.writeStaves.empty()) {
        return;
    }
    if (!options.writeChordSymbols
        && !options.writeRomanNumerals
        && !options.writeNashvilleNumbers) {
        return;
    }

    const auto& allRegions = section.regions;
    const auto& keyAreas   = section.keyAreas;

    // Split into in-selection vs. lookahead based on options.selectionEndTick.
    const size_t selectionCount = static_cast<size_t>(
        std::count_if(allRegions.begin(), allRegions.end(),
            [&options](const AnalyzedRegion& r) {
                return r.startTick < options.selectionEndTick;
            }));

    // Convert the Fraction-of-beats gate to an integer tick threshold once.
    // The pre-Phase-3b gate compared `(endTick - startTick) / DIVISION` against
    // the preference value as doubles; the integer form is exact for any
    // Fraction-typed option (including the default Fraction(1, 2) → 240 ticks).
    const int minDurationTicks =
        static_cast<int>(static_cast<int64_t>(options.minimumDisplayDurationBeats.numerator())
                         * Constants::DIVISION
                         / options.minimumDisplayDurationBeats.denominator());

    // Pre-compute pivot labels: needed before the main loop (to suppress duplicate
    // boundary markers at pivot transitions) and reused for final emission.
    // detectPivotChords is called once here instead of twice.
    std::vector<PivotLabel> allPivots;
    if (options.writeRomanNumerals && !options.writeStaves.empty()) {
        allPivots = detectPivotChords(allRegions, selectionCount);
    }

    // Bracket marker format: "[G:]" major, "[g:]" minor, "[D Dor:]" Dorian, etc.
    // Aldwell/Laitz: major-like modes uppercase tonic, minor-like modes lowercase.
    auto makeBracketMarker = [](const KeyArea& ka) -> std::string {
        const char* tonicRaw = keyModeTonicName(ka.keyFifths, ka.mode);
        std::string tonic(tonicRaw);
        const bool isMajorLike = (ka.mode == KeySigMode::Ionian
                                  || ka.mode == KeySigMode::Lydian
                                  || ka.mode == KeySigMode::Mixolydian);
        if (!isMajorLike && !tonic.empty() && tonic[0] >= 'A' && tonic[0] <= 'Z') {
            tonic[0] = static_cast<char>(tonic[0] + ('a' - 'A'));
        }
        if (ka.mode == KeySigMode::Ionian
            || ka.mode == KeySigMode::Aeolian
            || ka.mode == KeySigMode::HarmonicMinor
            || ka.mode == KeySigMode::MelodicMinor) {
            return "[" + tonic + ":]";
        }
        return "[" + tonic + " " + keyModeSuffix(ka.mode) + ":]";
    };

    score->startCmd(TranslatableString("undoableAction", "Add harmonic annotations to selection"));

    // Tracks the enclosing KeyArea as we iterate regions.  -1 = not yet entered.
    int activeKeyAreaId = -1;

    for (size_t i = 0; i < selectionCount; ++i) {
        const AnalyzedRegion& region = allRegions[i];

        // Divergence-C minimum duration gate.
        if (minDurationTicks > 0
            && (region.endTick - region.startTick) < minDurationTicks) {
            continue;
        }

        // ── KeyArea transition (Phase 5b) ─────────────────────────────────────
        // When the region's enclosing KeyArea changes, write a bracketed key-
        // prefix marker ("[G:]") at the new area's first tick — unless
        // detectPivotChords already placed a pivot label in the outgoing area
        // (the pivot communicates the transition; the bracket would be redundant).
        const int regionKeyAreaId = region.keyAreaId;
        if (options.writeRomanNumerals
            && regionKeyAreaId >= 0
            && regionKeyAreaId != activeKeyAreaId
            && activeKeyAreaId >= 0
            && regionKeyAreaId < static_cast<int>(keyAreas.size())) {
            const int prevAreaStart = keyAreas[activeKeyAreaId].startTick;
            const int newAreaStart  = keyAreas[regionKeyAreaId].startTick;
            const bool hasPivot = std::any_of(allPivots.begin(), allPivots.end(),
                [prevAreaStart, newAreaStart](const PivotLabel& pv) {
                    return pv.tick >= prevAreaStart && pv.tick < newAreaStart;
                });
            if (!hasPivot && newAreaStart < options.selectionEndTick) {
                const Fraction mTick = Fraction::fromTicks(newAreaStart);
                Segment* mSeg = score->tick2segment(mTick, true, SegmentType::ChordRest);
                if (mSeg) {
                    Harmony* bh = Factory::createHarmony(mSeg);
                    bh->setTrack(options.writeStaves.front() * VOICES);
                    bh->setParent(mSeg);
                    bh->setHarmonyType(HarmonyType::ROMAN);
                    bh->setHarmony(muse::String::fromStdString(
                        makeBracketMarker(keyAreas[regionKeyAreaId])));
                    score->undoAddElement(bh);
                }
            }
        }
        if (regionKeyAreaId >= 0) {
            activeKeyAreaId = regionKeyAreaId;
        }

        const Fraction rStart = Fraction::fromTicks(region.startTick);
        Segment* seg = score->tick2segment(rStart, true, SegmentType::ChordRest);
        if (!seg || seg->tick() >= Fraction::fromTicks(region.endTick)) {
            continue;
        }

        // Per-region key (accurate for status bar and chord symbol spelling).
        const int perRegionFifths = region.keyModeResult.keySignatureFifths;
        const auto perRegionMode  = region.keyModeResult.mode;

        // annotationResult: the region's committed reading. On the LEGACY arm it is re-contextualized
        // to the enclosing key area for Roman numerals (below). On the RECORD arm the strings come
        // from the record's derived facts instead, so it stays the committed reading — and its
        // isPedalPoint is false (the pedal block below never fires on the record path; OI-194).
        mu::composing::analysis::ChordAnalysisResult annotationResult = region.chordResult;

        std::string symText, romanText, nashvilleText;
        if (record) {
            // ── Record path ──
            // The Roman numeral is the record's PUBLISHED derived fact (jointRender form — §3.2 / §5.6
            // formatter continuity, #6), looked up by the region's start tick: the segment's OWN
            // committed-key numeral (A commits a coherent per-segment key sequence, so the legacy
            // transient-key area re-contextualization does not apply — an expected inference-driven
            // difference, P6). The Roman stays a PUBLISHED FACT, not a presentation derivation.
            if (const mu::composing::analysis::joint::RecordSegment* rs =
                    mu::composing::analysis::joint::noteView(*record, region.startTick).segment) {
                romanText = options.writeRomanNumerals ? rs->romanNumeral : std::string();
            }
            // The DISPLAY chord symbol is a PRESENTATION derivation (ratified D2 ruling + contract §3.3
            // amendment — display renderings are presentation, facts are published): the idiomatic,
            // spelling-aware symbol ("G7"/"Am7"/"Bdim7") derived from the record's committed reading
            // (annotationResult == region.chordResult, its class-quality carriage — seventh-ness —
            // completed in analyzeSectionFromRecord) via the SAME shared presentation formatter the
            // status-bar / legacy path uses (ChordSymbolFormatter::formatSymbol; #6). This REPLACES the
            // record's GRADING-form chordSymbol ("GDom7") — the batch-continuity fact stays on the
            // record, the display is derived here. A rootless chromatic class (rootPc < 0) renders no
            // symbol, matching the batch render's rootless "" (jointChordSymbol).
            const FormattedChordResult fmt = formatChordResultForStatusBar(score, annotationResult, perRegionFifths);
            symText = (options.writeChordSymbols && annotationResult.identity.rootPc >= 0)
                          ? fmt.symbol : std::string();
            // The Nashville number is a PRESENTATION derivation too (ratified §3.3 amendment — this
            // closes the P3a Nashville GAP): the shared ChordSymbolFormatter::formatNashvilleNumber
            // (via formatChordResultForStatusBar) renders it from the record's committed reading —
            // degree (recordFunctionDegree) + quality/seventh + bass role + key — with NO second
            // formatter (#6) and NO jointRenderNashville published on the record. The applied/chromatic
            // convention ("?" for a non-diatonic degree) is the legacy formatter's own, so both arms
            // coincide on shared readings (an inference-driven decode difference is not a formatter one).
            nashvilleText = options.writeNashvilleNumbers ? fmt.nashville : std::string();
        } else {
            // ── Legacy path (unchanged behaviour): re-contextualize to the enclosing key area, then
            // format via ChordSymbolFormatter. ──
            // Effective key for Roman numerals: enclosing KeyArea when available, per-region fallback.
            // This is the Phase 5b behavior: regions absorbed into an enclosing area get Romans in the
            // area's key, not the transient local key the confidence gate suppressed.
            int romanKeyFifths = perRegionFifths;
            KeySigMode romanKeyMode = perRegionMode;
            if (options.writeRomanNumerals
                && activeKeyAreaId >= 0
                && activeKeyAreaId < static_cast<int>(keyAreas.size())) {
                romanKeyFifths = keyAreas[activeKeyAreaId].keyFifths;
                romanKeyMode   = keyAreas[activeKeyAreaId].mode;
            }

            if (options.writeRomanNumerals
                && (romanKeyFifths != perRegionFifths || romanKeyMode != perRegionMode)) {
                const int ionianPc = ionianTonicPcFromFifths(romanKeyFifths);
                const int tonicPc  = (ionianPc + keyModeTonicOffset(romanKeyMode)) % 12;
                annotationResult.function.degree
                    = diatonicDegreeForRootPc(annotationResult.identity.rootPc,
                                              romanKeyFifths, romanKeyMode);
                annotationResult.function.diatonicToKey = (annotationResult.function.degree >= 0);
                annotationResult.function.keyTonicPc    = tonicPc;
                annotationResult.function.keyMode       = romanKeyMode;
            }

            const FormattedChordResult fmt = formatChordResultForStatusBar(score, annotationResult, perRegionFifths);
            symText = options.writeChordSymbols ? fmt.symbol : "";
            romanText = options.writeRomanNumerals ? fmt.roman : "";
            if (options.writeRomanNumerals && romanText.empty()
                    && annotationResult.identity.quality == ChordQuality::Unknown
                    && annotationResult.function.degree >= 0
                    && annotationResult.function.degree <= 6) {
                auto refinedForRoman = annotationResult;
                mu::notation::internal::forceChordTrackQualityFromKeyContext(refinedForRoman, romanKeyMode);
                if (refinedForRoman.identity.quality != ChordQuality::Unknown) {
                    romanText = mu::composing::analysis::ChordSymbolFormatter::formatRomanNumeral(refinedForRoman);
                }
            }
            nashvilleText = options.writeNashvilleNumbers ? fmt.nashville : "";
        }

        for (staff_idx_t si : options.writeStaves) {
            const track_idx_t track = si * VOICES;

            if (!symText.empty()) {
                Harmony* h = Factory::createHarmony(seg);
                h->setTrack(track);
                h->setParent(seg);
                h->setHarmonyType(HarmonyType::STANDARD);
                h->setHarmony(muse::String::fromStdString(symText));
                score->undoAddElement(h);
            }

            if (!romanText.empty()) {
                Harmony* h = Factory::createHarmony(seg);
                h->setTrack(track);
                h->setParent(seg);
                h->setHarmonyType(HarmonyType::ROMAN);
                h->setHarmony(muse::String::fromStdString(romanText));
                score->undoAddElement(h);
            }

            if (!nashvilleText.empty()) {
                Harmony* h = Factory::createHarmony(seg);
                h->setTrack(track);
                h->setParent(seg);
                h->setHarmonyType(HarmonyType::NASHVILLE);
                h->setHarmony(muse::String::fromStdString(nashvilleText));
                score->undoAddElement(h);
            }
        }

        // ── Pedal bass annotation ─────────────────────────────────────────────
        // When the chord analyzer identified a structural pedal point, write a
        // StaffText "X ped." (e.g. "G ped.", "Eb ped.") on the first write staff,
        // in the Roman numeral layer (alongside cadence markers and pivot labels).
        // Only written when Roman numeral mode is active.
        // RECORD PATH: this NEVER fires — analyzeSectionFromRecord sets isPedalPoint = false (the
        // pedal fact SUSPENDS on the record path; it re-expresses from the voice-independent
        // ornament-class successor, OI-194, when that increment delivers).
        if (options.writeRomanNumerals
                && !options.writeStaves.empty()
                && annotationResult.identity.isPedalPoint
                && annotationResult.identity.pedalBassPc >= 0) {
            // Build a bare root-name result for the pedal bass PC.
            mu::composing::analysis::ChordAnalysisResult pedalRoot = annotationResult;
            pedalRoot.identity.rootPc  = annotationResult.identity.pedalBassPc;
            pedalRoot.identity.bassPc  = annotationResult.identity.pedalBassPc;
            pedalRoot.identity.quality = ChordQuality::Major;
            pedalRoot.identity.extensions = 0;
            const std::string baseName = formatChordResultForStatusBar(score, pedalRoot, perRegionFifths).symbol;
            if (!baseName.empty()) {
                const std::string pedalText = baseName + " ped.";
                const track_idx_t pedTrack = options.writeStaves.front() * VOICES;
                StaffText* pt = Factory::createStaffText(seg);
                pt->setTrack(pedTrack);
                pt->setParent(seg);
                pt->setPlainText(muse::String::fromStdString(pedalText));
                score->undoAddElement(pt);
            }
        }
    }

    // ── Cadence markers and pivot labels (Roman numeral mode only) ──────────
    //
    // Cadence markers ("PAC", "HC", etc.) and pivot labels ("vi → ii") are
    // analytically meaningful annotations associated with the Roman numeral
    // layer.  They are suppressed in chord-symbol-only and Nashville modes.
    //
    // Both use the full allRegions vector (selection + lookahead) for
    // detection; writing is restricted to in-selection ticks only.
    if (options.writeRomanNumerals && !options.writeStaves.empty()) {
        const track_idx_t annotateTrack = options.writeStaves.front() * VOICES;

        const auto cadences = detectCadences(allRegions, selectionCount);
        for (const auto& marker : cadences) {
            const Fraction mTick = Fraction::fromTicks(marker.tick);
            Segment* mSeg = score->tick2segment(mTick, true, SegmentType::ChordRest);
            if (!mSeg) {
                continue;
            }
            StaffText* st = Factory::createStaffText(mSeg);
            st->setTrack(annotateTrack);
            st->setParent(mSeg);
            st->setPlainText(muse::String::fromStdString(marker.label));
            score->undoAddElement(st);
        }

        // allPivots pre-computed above; reuse here to avoid a second detectPivotChords call.
        for (const auto& pv : allPivots) {
            const Fraction pTick = Fraction::fromTicks(pv.tick);
            Segment* pSeg = score->tick2segment(pTick, true, SegmentType::ChordRest);
            if (!pSeg) {
                continue;
            }
            StaffText* pt = Factory::createStaffText(pSeg);
            pt->setTrack(annotateTrack);
            pt->setParent(pSeg);
            pt->setPlainText(muse::String::fromStdString(pv.label));
            score->undoAddElement(pt);
        }
    }

    score->endCmd();
}

} // namespace

// Phase 3b: thin wrapper over the unified analyzeSection() + emitter split.
// Builds the EmitAnnotationOptions that reproduce the pre-refactor behaviour
// (lookahead range for Roman numerals, chord-track-priority output staves,
// 0.5-beat default duration gate from the user preference) and forwards.
// Kept at this signature so existing call sites stay untouched.
void addHarmonicAnnotationsToSelection(mu::engraving::Score* score,
                                       bool writeChordSymbols,
                                       bool writeRomanNumerals,
                                       bool writeNashvilleNumbers)
{
    using namespace mu::engraving;

    if (!score) {
        return;
    }

    const Selection& sel = score->selection();
    if (sel.isNone()) {
        return;
    }

    if (!writeChordSymbols && !writeRomanNumerals && !writeNashvilleNumbers) {
        return;
    }

    Fraction startTick;
    Fraction endTick;
    staff_idx_t staffFirst = 0;
    staff_idx_t staffLast  = 0; // exclusive

    if (sel.isRange()) {
        startTick  = sel.tickStart();
        endTick    = sel.tickEnd();
        staffFirst = sel.staffStart();
        staffLast  = sel.staffEnd();
    } else {
        // List or single-element selection: derive range from selected notes.
        const std::vector<Note*> notes = sel.noteList();
        if (notes.empty()) {
            return;
        }
        startTick  = notes.front()->tick();
        endTick    = startTick;
        staffFirst = notes.front()->staffIdx();
        staffLast  = staffFirst + 1;
        for (const Note* n : notes) {
            const Fraction t    = n->tick();
            const Fraction tend = t + n->chord()->ticks();
            if (t < startTick)       startTick  = t;
            if (tend > endTick)      endTick    = tend;
            const staff_idx_t si = n->staffIdx();
            if (si < staffFirst)     staffFirst = si;
            if (si + 1 > staffLast)  staffLast  = si + 1;
        }
    }

    // Build analysis exclude set: chord track staves contribute symbols, not notes.
    std::set<size_t> excludeStaves = chordTrackExcludeStaves(score);

    // Chord-track priority rule: if any selected staff is a chord track staff,
    // write only to those; otherwise write to all selected staves.
    bool hasChordTrackInSelection = false;
    for (staff_idx_t si = staffFirst; si < staffLast; ++si) {
        if (isChordTrackStaff(score, si)) {
            hasChordTrackInSelection = true;
            break;
        }
    }

    EmitAnnotationOptions options;
    options.selectionEndTick = endTick.ticks();
    options.writeChordSymbols    = writeChordSymbols;
    options.writeRomanNumerals   = writeRomanNumerals;
    options.writeNashvilleNumbers = writeNashvilleNumbers;
    for (staff_idx_t si = staffFirst; si < staffLast; ++si) {
        if (!hasChordTrackInSelection || isChordTrackStaff(score, si)) {
            options.writeStaves.push_back(si);
        }
    }

    if (options.writeStaves.empty()) {
        return;
    }

    // Translate the user-pref double into the Fraction-typed option.  The
    // default 0.5 maps to Fraction(1, 2) → 240 ticks at DIVISION = 480, which
    // is exactly the pre-refactor gate.  A denominator of 1024 keeps any
    // non-default user preference within sub-tick precision so the integer
    // tick threshold matches the original double comparison.
    static muse::GlobalInject<mu::composing::IComposingAnalysisConfiguration> config;
    const auto* prefs = config.get().get();
    const double prefBeats = prefs ? prefs->minimumDisplayDurationBeats() : 0.5;
    constexpr int kFractionDenom = 1024;
    options.minimumDisplayDurationBeats =
        Fraction(static_cast<int>(prefBeats * kFractionDenom + 0.5), kFractionDenom);

    // Run harmonic analysis over an extended tick range when Roman numerals
    // are requested.  The lookahead regions are read-only: used for cadence
    // and pivot detection but never annotated.
    const Fraction lookaheadEndTick = writeRomanNumerals
        ? Fraction::fromTicks(endTick.ticks()
            + mu::composing::analysis::kMaxPivotLookaheadRegions
              * 4 * Constants::DIVISION)  // ~8 measures of lookahead
        : endTick;

    // Record path (default ON, useJointNotationRecord — the production notation analysis since the
    // user-ratified notation switch of 2026-07-27): derive the AnalyzedSection from the joint
    // estimator's whole-score notation record instead of the legacy Pass-0 stream, and emit the
    // record's derived chord-symbol/Roman strings (§5.6, A2 — the record IS the surface).
    // analyzeSectionFromRecord windows the whole-score record to [startTick, lookaheadEndTick). A
    // produce failure writes NOTHING (no legacy fallback — the record is the surface; #13 no silent
    // partial). Flag OFF -> the legacy path below runs byte-identically.
    const bool useRecord = prefs && prefs->useJointNotationRecord();
    if (useRecord) {
        // OI-204: the record's decode excludes the same chord-track staves the legacy
        // analyzeHarmonicRhythm arm below excludes from analysis input (arm-for-arm input parity).
        const auto rec = mu::composing::analysis::joint::produceNotationRecord(score, std::string(),
            mu::composing::analysis::joint::AnalysisSpan::wholeScore(), excludeStaves);
        if (!rec.ok) {
            return;
        }
        const auto section = mu::composing::analysis::analyzeSectionFromRecord(
            score, startTick, lookaheadEndTick, excludeStaves, rec.record);
        if (section.regions.empty()) {
            return;
        }
        emitHarmonicAnnotations(score, section, options, &rec.record);
        return;
    }

    const auto rawRegions = mu::notation::analyzeHarmonicRhythm(
        score, startTick, lookaheadEndTick, excludeStaves,
        mu::notation::HarmonicRegionGranularity::Smoothed);
    const auto section = mu::composing::analysis::analyzeSection(
        score, startTick, lookaheadEndTick, excludeStaves, rawRegions);

    if (section.regions.empty()) {
        return;
    }

    emitHarmonicAnnotations(score, section, options);
}

} // namespace mu::notation
