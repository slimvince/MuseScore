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

// ── Implode-to-chord-staff bridge ────────────────────────────────────────────
//
// Implements populateChordTrack() (declared in composing/analysis/region/harmonicrhythm.h).
//
// This file is intentionally separate from notationcomposingbridge.cpp so that
// a clean-branch submission of the chord-symbol annotation feature does not need
// to carry the chord-staff implode machinery.

#include <limits>
#include <set>
#include <string>

#include "engraving/dom/chord.h"
#include "engraving/dom/durationtype.h"
#include "engraving/dom/factory.h"
#include "engraving/dom/harmony.h"
#include "engraving/dom/key.h"
#include "engraving/dom/keysig.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/part.h"
#include "engraving/dom/rest.h"
#include "engraving/dom/pitchspelling.h"
#include "engraving/dom/property.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/sig.h"
#include "engraving/dom/staff.h"
#include "engraving/dom/stafftext.h"
#include "engraving/dom/tie.h"
#include "engraving/dom/tuplet.h"
#include "engraving/editing/editkeysig.h"
#include "engraving/types/constants.h"

#include "composing/analysis/chord/analysisutils.h"
#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/region/harmonicrhythm.h"
#include "composing/analysis/key/keymodeanalyzer.h"
#include "composing/analysis/section/sectionanalyzer.h"
#include "composing/analysis/section/sectionrecordadapter.h"   // analyzeSectionFromRecord (record path)
#include "composing/analysis/joint/jointnotationproducer.h"    // produceNotationRecord / noteView
#include "composing/analysis/joint/jointnotationrecord.h"      // NotationRecord / RecordSegment
#include "composing/icomposingchordstaffconfiguration.h"
#include "composing/icomposinganalysisconfiguration.h"         // useJointNotationRecord (record path flag)
#include "modularity/ioc.h"

#include "notationanalysisinternal.h"
#include "notationcomposingbridge.h"
#include "notationcomposingbridgehelpers.h"
#include "notationimplodebridge.h"
#include "composing/analysis/auditfirecounter.h"

using namespace mu::engraving;
using mu::notation::internal::scoreNoteSpelling;
using mu::composing::analysis::hasAssertiveKeyConfidence;
using mu::composing::analysis::detectCadences;

namespace {

using mu::composing::analysis::keyModeScaleIntervals;

// The tentative/assertive key-exposure buckets are no longer re-thresholded here: the section layer
// stores AnalyzedRegion::keyExposureBucket ONCE per arm (legacy from normalizedConfidence >= 0.5/0.8;
// record from the P1 gap constants), and this emitter reads it (#6). `bucket >= 1` == tentative,
// `bucket == 2` == assertive. The 0.5/0.8 literals now live at the legacy set site
// (sectionanalyzer.cpp::legacyKeyExposureBucket), legacy-arm-only, retiring with the legacy path.

// A declared PRESENTATION-TIMING constant (OI-182): the chord-track coalescer keeps consecutive
// same-chord sub-regions as one annotation UNLESS a re-annotation is ≥ this many ticks (2 quarter
// notes = 2 × Constants::DIVISION) past the previous one — re-annotating a chord at the second
// half-measure when the melody restarts over a sustained bass. It decides annotation TIMING, not
// inference; unchanged in role across both arms (a re-home, not a re-tune).
constexpr int kSameChordReannotationGap = 2 * 480; // 2 × Constants::DIVISION

double ticksToQuarterNoteBeats(int ticks)
{
    return static_cast<double>(ticks) / static_cast<double>(mu::engraving::Constants::DIVISION);
}

// LEGACY-ARM-ONLY behaviour: below the mode-suffix confidence threshold, an exotic mode's own suffix
// (e.g. "Dorian") falls back to its parent two-mode suffix ("major"/"minor"). On the RECORD ARM the
// region mode is ALWAYS Ionian/Aeolian by construction (C1), so keyModeSuffix(mode) == this fallback and
// the mode-suffix gate is INERT — the exotic-suffix branch cannot fire, and the 0.35 mode-suffix gate is
// unwired there (its measured constant stays recorded in exposure_constants.json, OI-182 disposition C1).
// The published modal reading (§3.4) is the successor fact; this fallback retires with the legacy path.
const char* fallbackModeSuffix(mu::composing::analysis::KeySigMode mode)
{
    return mu::composing::analysis::keyModeIsMajor(mode)
           ? mu::composing::analysis::keyModeSuffix(mu::composing::analysis::KeySigMode::Ionian)
           : mu::composing::analysis::keyModeSuffix(mu::composing::analysis::KeySigMode::Aeolian);
}

std::string keyAnnotationBaseLabel(int keyFifths,
                                   mu::composing::analysis::KeySigMode mode,
                                   double confidence,
                                   double modeNameConfidenceThreshold)
{
    const char* suffix = confidence >= modeNameConfidenceThreshold
                         ? mu::composing::analysis::keyModeSuffix(mode)
                         : fallbackModeSuffix(mode);

    return std::string(mu::composing::analysis::keyModeTonicName(keyFifths, mode))
           + " " + suffix;
}

std::string sanitizeChordTrackSymbolForHarmonyRenderer(const std::string& symbol)
{
    if (symbol.find("sus#5") == std::string::npos) {
        return symbol;
    }

    std::string sanitized = symbol;
    size_t pos = 0;
    while ((pos = sanitized.find("sus#5", pos)) != std::string::npos) {
        sanitized.replace(pos, 5, "sus(add#5)");
        pos += std::string("sus(add#5)").size();
    }

    return sanitized;
}

struct KeyAnnotationCandidate {
    size_t regionIdx = 0;
    size_t representativeRegionIdx = 0;
    int keySignatureFifths = 0;
    mu::composing::analysis::KeySigMode representativeMode = mu::composing::analysis::KeySigMode::Ionian;
    std::string baseLabel;
    bool hasAssertiveExposure = false;
    bool addQuestionMark = false;
    bool isOpeningRun = false;
};

std::vector<KeyAnnotationCandidate> collectStableKeyAnnotationCandidates(
    const std::vector<mu::composing::analysis::AnalyzedRegion>& regions,
    double modeNameConfidenceThreshold,
    double minKeyStabilityBeats)
{
    using mu::composing::analysis::AnalyzedRegion;

    struct PendingRun {
        bool active = false;
        size_t firstRegionIdx = 0;
        size_t representativeRegionIdx = 0;
        int startTick = 0;
        int endTick = 0;
        int keySignatureFifths = 0;
        mu::composing::analysis::KeySigMode representativeMode = mu::composing::analysis::KeySigMode::Ionian;
        std::string baseLabel;
        bool hasTentativeExposure = false;
        bool hasAssertiveExposure = false;
    };

    std::vector<KeyAnnotationCandidate> candidates;
    if (regions.empty()) {
        return candidates;
    }

    int lastWrittenKeyFifths = std::numeric_limits<int>::min();
    std::string lastWrittenLabel;
    PendingRun run;

    auto startRun = [&](size_t regionIdx, const AnalyzedRegion& region) {
        run.active = true;
        run.firstRegionIdx = regionIdx;
        run.representativeRegionIdx = regionIdx;
        run.startTick = region.startTick;
        run.endTick = region.endTick;
        run.keySignatureFifths = region.keyModeResult.keySignatureFifths;
        run.representativeMode = region.keyModeResult.mode;
        run.baseLabel = keyAnnotationBaseLabel(region.keyModeResult.keySignatureFifths,
                                               region.keyModeResult.mode,
                                               region.keyModeResult.normalizedConfidence,
                                               modeNameConfidenceThreshold);
        run.hasTentativeExposure = region.keyExposureBucket >= 1;   // stored per-arm bucket (>=1 == tentative)
        // Phase 3a: read AnalyzedRegion::hasAssertiveExposure (populated by
        // analyzeSection from the same hasAssertiveKeyConfidence helper) instead
        // of recomputing it here.
        run.hasAssertiveExposure = region.hasAssertiveExposure;
    };

    auto finishRun = [&]() {
        if (!run.active) {
            return;
        }

        const double durationBeats = ticksToQuarterNoteBeats(run.endTick - run.startTick);
        const bool isOpeningRun = (run.firstRegionIdx == 0);
        if (!run.hasTentativeExposure || (!isOpeningRun && durationBeats < minKeyStabilityBeats)) {
            run = PendingRun{};
            return;
        }

        if (run.keySignatureFifths == lastWrittenKeyFifths && run.baseLabel == lastWrittenLabel) {
            run = PendingRun{};
            return;
        }

        KeyAnnotationCandidate candidate;
        candidate.regionIdx = run.firstRegionIdx;
        candidate.representativeRegionIdx = run.representativeRegionIdx;
        candidate.keySignatureFifths = run.keySignatureFifths;
        candidate.representativeMode = run.representativeMode;
        candidate.baseLabel = run.baseLabel;
        candidate.hasAssertiveExposure = run.hasAssertiveExposure;
        candidate.addQuestionMark = !run.hasAssertiveExposure;
        candidate.isOpeningRun = (run.firstRegionIdx == 0);
        candidates.push_back(std::move(candidate));

        lastWrittenKeyFifths = run.keySignatureFifths;
        lastWrittenLabel = run.baseLabel;
        run = PendingRun{};
    };

    for (size_t regionIdx = 0; regionIdx < regions.size(); ++regionIdx) {
        const auto& region = regions[regionIdx];
        const std::string regionBaseLabel = keyAnnotationBaseLabel(region.keyModeResult.keySignatureFifths,
                                                                   region.keyModeResult.mode,
                                                                   region.keyModeResult.normalizedConfidence,
                                                                   modeNameConfidenceThreshold);

        if (!run.active) {
            startRun(regionIdx, region);
            continue;
        }

        const bool sameDisplayedKey = run.keySignatureFifths == region.keyModeResult.keySignatureFifths
                                      && run.baseLabel == regionBaseLabel;
        if (!sameDisplayedKey) {
            finishRun();
            startRun(regionIdx, region);
            continue;
        }

        run.endTick = region.endTick;
        run.hasTentativeExposure = run.hasTentativeExposure || region.keyExposureBucket >= 1;
        if (!run.hasAssertiveExposure && region.hasAssertiveExposure) {
            run.hasAssertiveExposure = true;
            run.representativeRegionIdx = regionIdx;
            run.representativeMode = region.keyModeResult.mode;
        }
    }

    finishRun();
    return candidates;
}

std::vector<mu::engraving::Fraction> collectSourceInferenceTicks(
    const mu::engraving::Score* score,
    const mu::engraving::Fraction& startTick,
    const mu::engraving::Fraction& endTick,
    const std::set<size_t>& excludeStaves)
{
    using namespace mu::engraving;

    std::vector<Fraction> ticks;
    std::set<int> seenTicks;
    ticks.push_back(startTick);
    seenTicks.insert(startTick.ticks());

    for (const Segment* seg = score->tick2segment(startTick, true, SegmentType::ChordRest);
         seg && seg->tick() < endTick;
         seg = seg->next1(SegmentType::ChordRest)) {
        bool hasSourceChord = false;
        for (size_t si = 0; si < score->nstaves() && !hasSourceChord; ++si) {
            if (excludeStaves.count(si) || !mu::notation::internal::staffIsEligible(score, si, seg->tick())) {
                continue;
            }

            for (int voice = 0; voice < VOICES && !hasSourceChord; ++voice) {
                const ChordRest* chordRest = seg->cr(static_cast<track_idx_t>(si) * VOICES + voice);
                hasSourceChord = chordRest && chordRest->isChord() && !chordRest->isGrace();
            }
        }

        if (hasSourceChord && seenTicks.insert(seg->tick().ticks()).second) {
            ticks.push_back(seg->tick());
        }
    }

    return ticks;
}

bool sameUserFacingInference(const mu::composing::analysis::AnalyzedRegion& lhs,
                             const mu::composing::analysis::AnalyzedRegion& rhs)
{
    return lhs.chordResult.identity.rootPc == rhs.chordResult.identity.rootPc
           && lhs.chordResult.identity.quality == rhs.chordResult.identity.quality
           && lhs.keyModeResult.keySignatureFifths == rhs.keyModeResult.keySignatureFifths
           && lhs.keyModeResult.mode == rhs.keyModeResult.mode
           && lhs.keyExposureBucket == rhs.keyExposureBucket;   // stored per-arm bucket (set once, #6)
}


// Returns the tuplet on the specified track at this segment, or nullptr if none.
mu::engraving::Tuplet* findTupletOnTrack(
    mu::engraving::Segment* seg,
    mu::engraving::track_idx_t track)
{
    using namespace mu::engraving;
    if (!seg) {
        return nullptr;
    }
    EngravingItem* el = seg->element(track);
    if (!el || !el->isChordRest()) {
        return nullptr;
    }
    return toChordRest(el)->tuplet();
}

mu::engraving::Chord* addChordChainFromPitches(
    mu::engraving::Score* sc,
    const mu::engraving::Fraction& startTick,
    const mu::engraving::Fraction& endTick,
    mu::engraving::track_idx_t track,
    const std::vector<int>& midiPitches,
    int keySignatureFifths)
{
    using namespace mu::engraving;

    if (endTick <= startTick || midiPitches.empty()) {
        return nullptr;
    }

    Measure* startMeasure = sc->tick2measure(startTick);
    if (!startMeasure) {
        return nullptr;
    }

    Segment* seg = startMeasure->undoGetSegment(SegmentType::ChordRest, startTick);
    if (!seg) {
        return nullptr;
    }

    const Key key = Key(keySignatureFifths);
    const Fraction totalDur = endTick - startTick;

    Tuplet* srcTuplet = findTupletOnTrack(seg, track);
    if (srcTuplet) {
        const Fraction elemDur = srcTuplet->baseLen().fraction()
                                 * srcTuplet->ratio().denominator()
                                 / srcTuplet->ratio().numerator();
        if (totalDur == elemDur) {
            Measure* m = sc->tick2measure(startTick);
            if (!m) {
                return nullptr;
            }


            // Remove any stale ChordRest elements on the target track within the tuplet span, regardless of their tuplet association.
            const Fraction tupFrom = srcTuplet->tick();
            const Fraction tupTo   = tupFrom + srcTuplet->ticks();
            for (Segment* clearSeg = sc->tick2segment(tupFrom, true, SegmentType::ChordRest);
                 clearSeg && clearSeg->tick() < tupTo;
                 clearSeg = clearSeg->next1(SegmentType::ChordRest)) {
                ChordRest* stale = toChordRest(clearSeg->element(track));
                if (stale) {
                    sc->undoRemoveElement(stale);
                }
            }
            // Now make the gap for the tuplet.
            Segment* tupSeg = sc->tick2segment(srcTuplet->tick(), true, SegmentType::ChordRest);
            if (tupSeg) {
                sc->makeGap(tupSeg, track, srcTuplet->ticks(), nullptr);
            }

            Tuplet* dstTuplet = Factory::createTuplet(m);
            dstTuplet->setRatio(srcTuplet->ratio());
            dstTuplet->setBaseLen(srcTuplet->baseLen());
            dstTuplet->setTicks(srcTuplet->ticks());
            dstTuplet->setTrack(track);
            dstTuplet->setTick(srcTuplet->tick());
            dstTuplet->setParent(m);

            Fraction slotTick = srcTuplet->tick();
            const int nSlots = srcTuplet->ratio().numerator();
            for (int i = 0; i < nSlots; ++i) {
                Rest* r = Factory::createRest(sc->dummy()->segment());
                r->setTrack(track);
                r->setDurationType(dstTuplet->baseLen());
                r->setTicks(dstTuplet->baseLen().fraction());
                r->setTuplet(dstTuplet);
                sc->undoAddCR(r, m, slotTick);
                slotTick += elemDur;
            }

            seg = m->undoGetSegment(SegmentType::ChordRest, startTick);

            // Remove any rest in the tuplet slot where the chord will be added
            if (seg) {
                ChordRest* crInSlot = toChordRest(seg->element(track));
                if (crInSlot && crInSlot->tuplet() == dstTuplet && crInSlot->isRest()) {
                    sc->undoRemoveElement(crInSlot);
                }
            }

            Chord* chord = Factory::createChord(sc->dummy()->segment());
            chord->setTrack(track);
            chord->setDurationType(dstTuplet->baseLen());
            chord->setTicks(dstTuplet->baseLen().fraction());
            chord->setTuplet(dstTuplet);

            for (int pitch : midiPitches) {
                Note* note = Factory::createNote(chord);
                note->setPitch(pitch);
                const int tpc = pitch2tpc(pitch, key, Prefer::NEAREST);
                note->setTpc1(tpc);
                note->setTpc2(tpc);
                chord->add(note);
            }

            sc->undoAddCR(chord, m, startTick);
            return chord;
        }
    }

    Fraction remaining = totalDur;
    Fraction tick = startTick;
    Chord* firstChord = nullptr;
    Note* prevNote0 = nullptr;

    while (remaining > Fraction(0, 1)) {
        if (track % VOICES != 0) {
            sc->expandVoice(seg, track);
        }

        const Fraction segCapacity = seg->measure()->endTick() - tick;
        const Fraction chunkDur = std::min(remaining, segCapacity);
        const Fraction gapped = sc->makeGap(seg, track, chunkDur, nullptr);
        if (gapped.isZero()) {
            break;
        }

        const std::vector<TDuration> durations = toDurationList(gapped, true);
        Fraction chunkTick = tick;
        Note* prevNoteLocal = prevNote0;

        for (const TDuration& d : durations) {
            Measure* measure = sc->tick2measure(chunkTick);
            if (!measure) {
                break;
            }

            Chord* chord = Factory::createChord(sc->dummy()->segment());
            chord->setTrack(track);
            chord->setDurationType(d);
            chord->setTicks(d.fraction());

            for (int pitch : midiPitches) {
                Note* note = Factory::createNote(chord);
                note->setPitch(pitch);
                const int tpc = pitch2tpc(pitch, key, Prefer::NEAREST);
                note->setTpc1(tpc);
                note->setTpc2(tpc);
                chord->add(note);
            }

            sc->undoAddCR(chord, measure, chunkTick);

            if (!firstChord) {
                firstChord = chord;
            }

            if (prevNoteLocal) {
                const Chord* prevChord = prevNoteLocal->chord();
                for (size_t i = 0; i < std::min(prevChord->notes().size(), chord->notes().size()); ++i) {
                    Note* n1 = prevChord->notes()[i];
                    Note* n2 = chord->notes()[i];
                    Tie* tie = Factory::createTie(sc->dummy());
                    tie->setStartNote(n1);
                    tie->setEndNote(n2);
                    tie->setTick(n1->tick());
                    tie->setTick2(n2->tick());
                    tie->setTrack(track);
                    n1->setTieFor(tie);
                    n2->setTieBack(tie);
                    sc->undoAddElement(tie);
                }
            }

            prevNoteLocal = chord->notes().empty() ? nullptr : chord->notes().front();
            chunkTick += d.fraction();
        }

        prevNote0 = prevNoteLocal;
        remaining -= gapped;
        tick = chunkTick;

        if (remaining > Fraction(0, 1)) {
            Measure* nextMeasure = sc->tick2measure(tick);
            seg = nextMeasure ? nextMeasure->undoGetSegment(SegmentType::ChordRest, tick) : nullptr;
            if (!seg) {
                break;
            }
        }
    }

    return firstChord;
}

void setExplicitRestRange(mu::engraving::Score* sc,
                          const mu::engraving::Fraction& startTick,
                          mu::engraving::track_idx_t track,
                          const mu::engraving::Fraction& duration,
                          mu::engraving::Tuplet* tuplet = nullptr)
{
    if (!sc || duration <= mu::engraving::Fraction(0, 1)) {
        return;
    }

    sc->setRest(startTick, track, duration, false, tuplet, false);
}

} // anonymous namespace

namespace mu::notation {

bool emitImplodedChordTrack(
    mu::engraving::Score* score,
    const mu::composing::analysis::AnalyzedSection& section,
    const mu::engraving::Fraction& startTick,
    const mu::engraving::Fraction& endTick,
    mu::engraving::staff_idx_t trebleStaffIdx,
    bool useCollectedTones,
    const mu::composing::analysis::joint::NotationRecord* record)
{
    using namespace mu::engraving;
    using namespace mu::composing::analysis;   // makes the nested `joint::` namespace visible too
    using mu::composing::analysis::KeySigMode;  // disambiguate from mu::engraving::KeyMode

    // record != nullptr selects the RECORD ARM (seams part 2): the Roman is the record's published
    // fact, a rootless class writes no symbol, and the borrowed-key search is C1 two-mode. Null on the
    // legacy arm, where every record-arm branch below is inert -> byte-identical.
    const bool recordArm = (record != nullptr);

    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:556:branches:1", !score || endTick <= startTick)) {
        return false;
    }

    static muse::GlobalInject<mu::composing::IComposingChordStaffConfiguration> chordStaffConfig;
    const mu::composing::IComposingChordStaffConfiguration* prefs = chordStaffConfig.get().get();
    static muse::GlobalInject<mu::composing::IComposingAnalysisConfiguration> analysisConfig;
    const mu::composing::IComposingAnalysisConfiguration* analysisPrefs = analysisConfig.get().get();

    const staff_idx_t bassStaffIdx = trebleStaffIdx + 1;
    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:566:branches:1", bassStaffIdx >= score->nstaves())) {
        return false;
    }

    // The target staves are excluded from the source-side scan that produces
    // inference ticks; the analysis-side excludeStaves is whatever
    // populateChordTrack passed to analyzeSection.
    const std::set<size_t> excludeStaves = {
        static_cast<size_t>(trebleStaffIdx),
        static_cast<size_t>(bassStaffIdx)
    };

    // ── Consume analyzed regions ─────────────────────────────────────────────
    const auto& displayRegions = section.regions;
    std::vector<AnalyzedRegion> regions;
    const auto inferenceTicks = collectSourceInferenceTicks(score, startTick, endTick, excludeStaves);

    auto selectDisplayRegionForTick = [&](const Fraction& tick) -> const AnalyzedRegion* {
        const int tickValue = tick.ticks();
        const auto containingRegion = std::find_if(displayRegions.begin(), displayRegions.end(), [tickValue](const auto& region) {
            return region.startTick <= tickValue && tickValue < region.endTick;
        });
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:588:branches:1", containingRegion != displayRegions.end())) {
            return &*containingRegion;
        }

        const Measure* measure = score->tick2measure(tick);
        const auto nextRegion = std::find_if(displayRegions.begin(), displayRegions.end(), [tickValue](const auto& region) {
            return region.startTick >= tickValue;
        });
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:596:branches:1", measure && nextRegion != displayRegions.end())) {
            const Measure* nextMeasure = score->tick2measure(Fraction::fromTicks(nextRegion->startTick));
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:598:branches:1", nextMeasure == measure)) {
                return &*nextRegion;
            }
        }

        const auto previousRegion = std::find_if(displayRegions.rbegin(), displayRegions.rend(), [tickValue](const auto& region) {
            return region.endTick <= tickValue;
        });
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:606:branches:1", measure && previousRegion != displayRegions.rend())) {
            const Measure* previousMeasure = score->tick2measure(Fraction::fromTicks(previousRegion->startTick));
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:608:branches:1", previousMeasure == measure)) {
                return &*previousRegion;
            }
        }

        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:613:branches:1", nextRegion != displayRegions.end())) {
            return &*nextRegion;
        }
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:616:branches:1", previousRegion != displayRegions.rend())) {
            return &*previousRegion;
        }

        return nullptr;
    };

    regions.reserve(inferenceTicks.size());
    for (size_t tickIndex = 0; tickIndex < inferenceTicks.size(); ++tickIndex) {
        const Fraction regionStart = inferenceTicks[tickIndex];
        const Fraction regionEnd = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:627:branches:1", tickIndex + 1 < inferenceTicks.size())
                                   ? inferenceTicks[tickIndex + 1]
                                   : endTick;
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:629:branches:1", regionEnd <= regionStart)) {
            continue;
        }

        const AnalyzedRegion* displayRegion = selectDisplayRegionForTick(regionStart);
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:634:branches:1", !displayRegion)) {
            continue;
        }

        AnalyzedRegion region = *displayRegion;
        region.startTick = regionStart.ticks();
        region.endTick = regionEnd.ticks();

        auto localTones = mu::notation::internal::collectRegionTones(
            score, region.startTick, region.endTick, excludeStaves);
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:644:branches:1", !localTones.empty())) {
            region.tones = std::move(localTones);
        }

        regions.push_back(std::move(region));
    }

    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:651:branches:1", regions.empty())) {
        return false;
    }

    // ── Coalesce consecutive regions with the same user-facing chord ─────────
    // Inference ticks are collected from every chord attack in the source staves,
    // including tied-note continuations.  This can split a single display region
    // (e.g. [2/4, 4/4)) into several inference-tick sub-regions that share the
    // same chord identity.  Merging them here prevents the chord track from
    // writing a new chord+harmony annotation for each inference tick, which would
    // over-segment the chord track relative to what the analysis prescribes.
    //
    // Exception: when consecutive same-chord sub-regions are separated by ≥ 2 quarter
    // notes (2 * Constants::DIVISION ticks) from the previous annotation, keep them
    // separate.  This re-annotates a chord at the second half-measure position when
    // the melody restarts over a sustained bass (e.g. Corelli op01n08d m24 beat 3),
    // while still merging eighth-note sub-regions and the first beat following a
    // harmonic annotation (gap < 2 beats).
    {
        // kSameChordReannotationGap: the declared presentation-timing constant (OI-182), namespace-scope.
        std::vector<AnalyzedRegion> merged;
        merged.reserve(regions.size());
        for (auto& r : regions) {
            bool sameInf = !merged.empty() && sameUserFacingInference(merged.back(), r);
            const int gapFromLastAnnotation = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:675:branches:1", merged.empty()) ? 0 : (r.startTick - merged.back().startTick);
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:676:branches:1", sameInf && gapFromLastAnnotation < kSameChordReannotationGap)) {
                // Extend the last region to cover this inference window.
                merged.back().endTick = r.endTick;
                // Accumulate tones so voicing can draw on the full merged span.
                for (const auto& tone : r.tones) {
                    merged.back().tones.push_back(tone);
                }
            } else {
                merged.push_back(std::move(r));
            }
        }
        regions = std::move(merged);
    }

    // ── Clear target region ──────────────────────────────────────────────────
    // Remove all existing content (notes, rests, annotations) from both staves
    // in voice 0 within the time range.  Measure rests that extend beyond the
    // target range are split: portions outside the range become proper rests.
    const track_idx_t trebleTrack = trebleStaffIdx * VOICES;
    const track_idx_t bassTrack   = bassStaffIdx * VOICES;
    for (track_idx_t track : { trebleTrack, bassTrack }) {
        // Walk each measure overlapping the target range.
        for (Measure* m = score->tick2measure(startTick);
             m && m->tick() < endTick;
             m = m->nextMeasure()) {
            const Fraction mStart = m->tick();
            const Fraction mEnd   = m->endTick();
            const Fraction clearFrom = std::max(mStart, startTick);
            const Fraction clearTo   = std::min(mEnd, endTick);

            // ── Tuplet-aware clearing ───────────────────────────────────
            // If source tracks have a tuplet at this position, we must
            // clear the full tuplet span (not just the single-element
            // range) and avoid calling setRest for the tuplet zone — the
            // tuplet path in addChordChainFromPitches handles it.
            Segment* chkSeg = score->tick2segment(clearFrom, true,
                                                   SegmentType::ChordRest);
            Tuplet* srcTup = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:713:branches:1", chkSeg) ? findTupletOnTrack(chkSeg, track)
                                    : nullptr;
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:715:branches:1", srcTup)) {
                const Fraction tupFrom = srcTup->tick();
                const Fraction tupTo   = tupFrom + srcTup->ticks();

                // Remove non-tuplet ChordRests that overlap the full
                // tuplet span.  Split them outside the tuplet range.
                std::vector<ChordRest*> toRemove;
                for (Segment* seg = m->first(SegmentType::ChordRest);
                     seg; seg = seg->next(SegmentType::ChordRest)) {
                    ChordRest* cr = toChordRest(seg->element(track));
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:725:branches:1", !cr || cr->tuplet())) {
                        continue;
                    }
                    const Fraction crStart = cr->tick();
                    const Fraction crEnd   = crStart + cr->actualTicks();
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:730:branches:1", crStart < tupTo && crEnd > tupFrom)) {
                        toRemove.push_back(cr);
                    }
                }

                for (ChordRest* cr : toRemove) {
                    const Fraction crStart = cr->tick();
                    const Fraction crEnd   = crStart + cr->actualTicks();

                    // Extract pitches before removal (for chord cloning).
                    std::vector<int> pitches;
                    int crKeyFifths = 0;
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:742:branches:1", cr->isChord())) {
                        for (const Note* n : toChord(cr)->notes()) {
                            pitches.push_back(n->pitch());
                        }
                        // Get key context for TPC derivation.
                        crKeyFifths = static_cast<int>(
                            cr->staff()->keySigEvent(crStart).key());
                    }

                    score->undoRemoveElement(cr);

                    // Recreate content outside the tuplet range.
                    // If it was a chord, clone as tied notes; if rest,
                    // create rests.
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:756:branches:1", crStart < tupFrom)) {
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:757:branches:1", !pitches.empty())) {
                            addChordChainFromPitches(
                                score, crStart, tupFrom, track,
                                pitches, crKeyFifths);
                        } else {
                            setExplicitRestRange(score, crStart, track,
                                                 tupFrom - crStart);
                        }
                    }
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:766:branches:1", crEnd > tupTo)) {
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:767:branches:1", !pitches.empty())) {
                            addChordChainFromPitches(
                                score, tupTo, crEnd, track,
                                pitches, crKeyFifths);
                        } else {
                            setExplicitRestRange(score, tupTo, track,
                                                 crEnd - tupTo);
                        }
                    }
                }
                // No setRest inside the tuplet range — tuplet path will
                // call makeGap + create tuplet + fill with rests/notes.
                continue;
            }

            // ── Normal (non-tuplet) clearing ────────────────────────────
            std::vector<ChordRest*> toRemove;
            for (Segment* seg = m->first(SegmentType::ChordRest);
                 seg; seg = seg->next(SegmentType::ChordRest)) {
                ChordRest* cr = toChordRest(seg->element(track));
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:787:branches:1", !cr)) {
                    continue;
                }
                const Fraction crStart = cr->tick();
                const Fraction crEnd   = crStart + cr->actualTicks();
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:792:branches:1", crStart < clearTo && crEnd > clearFrom)) {
                    toRemove.push_back(cr);
                }
            }

            for (ChordRest* cr : toRemove) {
                const Fraction crStart = cr->tick();
                const Fraction crEnd   = crStart + cr->actualTicks();

                score->undoRemoveElement(cr);

                // Re-fill portions outside [clearFrom, clearTo) with rests.
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:804:branches:1", crStart < clearFrom)) {
                    setExplicitRestRange(score, crStart, track,
                                         clearFrom - crStart);
                }
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:808:branches:1", crEnd > clearTo)) {
                    setExplicitRestRange(score, clearTo, track,
                                         crEnd - clearTo);
                }
            }

            // Fill the cleared range with rests (overwritten by notes later).
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:815:branches:1", !toRemove.empty())) {
                setExplicitRestRange(score, clearFrom, track,
                                     clearTo - clearFrom);
            }
        }
    }

    // Remove existing annotations (Harmony + StaffText) on the target staves.
    for (Segment* s = score->tick2segment(startTick, true, SegmentType::ChordRest);
         s && s->tick() < endTick;
         s = s->next1(SegmentType::ChordRest)) {
        std::vector<EngravingItem*> toRemove;
        for (EngravingItem* ann : s->annotations()) {
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:828:branches:1", !ann->isHarmony() && !ann->isStaffText())) {
                continue;
            }
            const track_idx_t t = ann->track();
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:832:branches:1", t / VOICES == trebleStaffIdx || t / VOICES == bassStaffIdx)) {
                toRemove.push_back(ann);
            }
        }
        for (EngravingItem* ann : toRemove) {
            score->undoRemoveElement(ann);
        }
    }

    // Note: KeySig clearing is not needed here — undoChangeKeySig() in the
    // populate loop handles creating or updating key sigs at each boundary.

    const double modeNameConfidenceThreshold = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:845:branches:1", analysisPrefs)
                                               ? analysisPrefs->modeNameConfidenceThreshold()
                                               : 0.35;
    const double minimumDisplayDurationBeats = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:848:branches:1", analysisPrefs)
                                               ? analysisPrefs->minimumDisplayDurationBeats()
                                               : 0.5;
    const double minKeyStabilityBeats = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:851:branches:1", analysisPrefs)
                                        ? analysisPrefs->minKeyStabilityBeats()
                                        : 8.0;
    const auto keyAnnotationCandidates = collectStableKeyAnnotationCandidates(regions,
                                                                              modeNameConfidenceThreshold,
                                                                              minKeyStabilityBeats);

    // ── Populate ─────────────────────────────────────────────────────────────
    bool anyWritten = false;
    size_t nextKeyAnnotationIdx = 0;
    int prevAssertiveKeyFifths = std::numeric_limits<int>::min();
    KeySigMode prevAssertiveMode = static_cast<KeySigMode>(-1);
    size_t prevAssertiveRegionIdx = 0;

    for (size_t regionIdx = 0; regionIdx < regions.size(); ++regionIdx) {
        const auto& region = regions[regionIdx];
        const Fraction rStart = Fraction::fromTicks(region.startTick);
        const Fraction rEnd   = Fraction::fromTicks(region.endTick);
        const double regionDurationBeats = ticksToQuarterNoteBeats(region.endTick - region.startTick);
        const bool passesMinimumDisplayDuration = regionDurationBeats >= minimumDisplayDurationBeats;

        const auto& chord = region.chordResult;
        const int localKeyFifths = region.keyModeResult.keySignatureFifths;
        const KeySigMode localMode  = region.keyModeResult.mode;
        // Phase 3a: read AnalyzedRegion::hasAssertiveExposure populated by
        // analyzeSection() rather than recomputing it here.
        const bool allowAssertiveKeyExposure = region.hasAssertiveExposure;

        // ── Key signature + mode annotation at key/mode boundaries ───────
        const bool writeKeyAnnotations = !prefs || prefs->chordStaffWriteKeyAnnotations();
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:880:branches:1", writeKeyAnnotations
            && nextKeyAnnotationIdx < keyAnnotationCandidates.size()
            && keyAnnotationCandidates[nextKeyAnnotationIdx].regionIdx == regionIdx)) {
            const KeyAnnotationCandidate& keyCandidate = keyAnnotationCandidates[nextKeyAnnotationIdx];
            // Insert a key signature only when the inferred key differs from
            // what is already notated on the chord track staves at this tick.
            // This avoids redundant key sigs while still annotating mode changes
            // (which key signatures alone cannot express).
            const int notatedFifths = static_cast<int>(
                score->staff(trebleStaffIdx)->keySigEvent(rStart).concertKey());
            const int sourceNotatedFifths = static_cast<int>(score->staff(0)->keySigEvent(rStart).concertKey());
            const bool allowKeySignatureExposure = keyCandidate.hasAssertiveExposure
                                                   || (keyCandidate.isOpeningRun
                                                       && keyCandidate.keySignatureFifths == sourceNotatedFifths);

            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:895:branches:1", allowKeySignatureExposure && keyCandidate.keySignatureFifths != notatedFifths)) {
                Measure* m = score->tick2measure(rStart);
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:897:branches:1", m)) {
                    KeySigEvent kse;
                    kse.setConcertKey(Key(keyCandidate.keySignatureFifths));
                    kse.setKey(Key(keyCandidate.keySignatureFifths));

                    // Staff-local key sig: create the element on each chord
                    // staff individually, without propagating to other staves.
                    for (staff_idx_t si : { trebleStaffIdx, bassStaffIdx }) {
                        Segment* ksSeg = m->undoGetSegment(
                            SegmentType::KeySig, rStart);
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:907:branches:1", !ksSeg)) {
                            continue;
                        }
                        const track_idx_t track = si * VOICES;
                        KeySig* existing = toKeySig(ksSeg->element(track));
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:912:branches:1", existing)) {
                            existing->undoChangeProperty(
                                Pid::GENERATED, false);
                            score->undo(new ChangeKeySig(
                                existing, kse, existing->showCourtesy()));
                        } else {
                            KeySig* ks = Factory::createKeySig(ksSeg);
                            ks->setParent(ksSeg);
                            ks->setTrack(track);
                            ks->setKeySigEvent(kse);
                            score->undoAddElement(ks);
                        }
                        score->staff(si)->setKey(rStart, kse);
                    }
                }
            }

            // Mode staff text above treble (e.g. "C major", "D Dorian").
            // Always written at key/mode boundaries — key sigs can't express
            // mode (keySig=0 could be C major, D Dorian, E Phrygian, …).
            Segment* textSeg = score->tick2segment(rStart, true,
                                                    SegmentType::ChordRest);
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:934:branches:1", textSeg)) {
                using mu::composing::analysis::keyModeTonicOffset;
                using mu::composing::analysis::keyModeIsMajor;

                std::string modeLabel = keyCandidate.baseLabel;
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:939:branches:1", keyCandidate.addQuestionMark)) {
                    modeLabel += "?";
                }

                // Key relationship annotation (skip for the first region).
                // Written separately below the first stave.
                std::string relationLabel;
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:946:branches:1", keyCandidate.hasAssertiveExposure
                    && prevAssertiveKeyFifths != std::numeric_limits<int>::min())) {
                    auto tonicPcFromKey = [](int fifths, KeySigMode mode) -> int {
                        const int ionianPc = ((fifths * 7) % 12 + 12) % 12;
                        return (ionianPc + keyModeTonicOffset(mode)) % 12;
                    };

                    const int prevTonicPc  = tonicPcFromKey(prevAssertiveKeyFifths, prevAssertiveMode);
                    const int localTonicPc = tonicPcFromKey(keyCandidate.keySignatureFifths,
                                                            keyCandidate.representativeMode);
                    const bool prevMajor   = keyModeIsMajor(prevAssertiveMode);
                    const bool localMajor  = keyModeIsMajor(keyCandidate.representativeMode);
                    const int fifthsDelta  = keyCandidate.keySignatureFifths - prevAssertiveKeyFifths;

                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:960:branches:1", prevAssertiveKeyFifths == keyCandidate.keySignatureFifths
                        && prevMajor != localMajor)) {
                        relationLabel = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:963:branches:1", localMajor)
                            ? "(\u2192 relative maj)"
                            : "(\u2192 relative min)";
                    } else if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:965:branches:1", prevTonicPc == localTonicPc
                               && prevMajor != localMajor)) {
                        relationLabel = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:968:branches:1", localMajor)
                            ? "(\u2192 parallel maj)"
                            : "(\u2192 parallel min)";
                    } else if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:970:branches:1", fifthsDelta == 1)) {
                        relationLabel = "(\u2192 dominant key)";
                    } else if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:972:branches:1", fifthsDelta == -1)) {
                        relationLabel = "(\u2192 subdominant key)";
                    } else if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:974:branches:1", fifthsDelta != 0)) {
                        relationLabel = "(\u2192 "
                            + std::to_string(std::abs(fifthsDelta))
                            + (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:977:branches:1", fifthsDelta > 0) ? "\u266f" : "\u266d")
                            + ")";
                    }
                }

                // Key/mode label above first stave.
                StaffText* st = Factory::createStaffText(textSeg);
                st->setTrack(trebleTrack);
                st->setParent(textSeg);
                st->setPlainText(muse::String::fromStdString(modeLabel));
                score->undoAddElement(st);

                // Key relationship annotation below first stave.
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:990:branches:1", !relationLabel.empty())) {
                    StaffText* rt = Factory::createStaffText(textSeg);
                    rt->setTrack(trebleTrack);
                    rt->setParent(textSeg);
                    rt->setPlacement(mu::engraving::PlacementV::BELOW);
                    rt->setPlainText(muse::String::fromStdString(relationLabel));
                    score->undoAddElement(rt);
                }

                // Modulation path: find the pivot chord (diatonic to both
                // old and new keys) by walking backward from the boundary.
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1001:branches:1", keyCandidate.hasAssertiveExposure
                    && prevAssertiveKeyFifths != std::numeric_limits<int>::min()
                    && (keyCandidate.keySignatureFifths != prevAssertiveKeyFifths
                        || keyCandidate.representativeMode != prevAssertiveMode))) {
                    // Build the new key's scale pitch class set.
                    const int newIonianPc = mu::composing::analysis::ionianTonicPcFromFifths(keyCandidate.keySignatureFifths);
                    const int newTonicOffset = keyModeTonicOffset(keyCandidate.representativeMode);
                    const auto& newScale = keyModeScaleIntervals(keyCandidate.representativeMode);
                    bool newScalePcs[12] = {};
                    const int newTonicPc = (newIonianPc + newTonicOffset) % 12;
                    for (int iv : newScale) {
                        newScalePcs[(newTonicPc + iv) % 12] = true;
                    }

                    // Walk backward from the boundary looking for a chord
                    // that is diatonic to the OLD key (degree >= 0) AND whose
                    // root falls in the NEW key's scale.
                    std::string pivotText;
                    for (size_t j = keyCandidate.regionIdx; j > prevAssertiveRegionIdx; --j) {
                        const auto& prev = regions[j - 1].chordResult;
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1021:branches:1", prev.function.degree < 0)) {
                            continue;  // non-diatonic in old key
                        }
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1024:branches:1", !newScalePcs[prev.identity.rootPc])) {
                            continue;  // not in new scale
                        }
                        // Found the pivot — format in both keys.
                        const std::string oldRoman =
                            ChordSymbolFormatter::formatRomanNumeral(prev);

                        // Re-derive degree in the new key for the roman
                        // numeral label.  Copy the chord result and override
                        // only the degree field.
                        ChordAnalysisResult pivotInNew = prev;
                        pivotInNew.function.degree = internal::diatonicDegreeForRootPc(
                            prev.identity.rootPc,
                            keyCandidate.keySignatureFifths,
                            keyCandidate.representativeMode);
                        const std::string newRoman =
                            ChordSymbolFormatter::formatRomanNumeral(pivotInNew);

                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1042:branches:1", !oldRoman.empty() && !newRoman.empty())) {
                            // New format: "vi → ii"  (U+2192 RIGHT ARROW).
                            // Left side = Roman numeral in the outgoing key;
                            // right side = Roman numeral in the incoming key.
                            pivotText = oldRoman + " \u2192 " + newRoman;
                        }
                        break;
                    }

                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1051:branches:1", pivotText.empty())) {
                        pivotText = "direct modulation";
                    }

                    StaffText* pt = Factory::createStaffText(textSeg);
                    pt->setTrack(bassTrack);
                    pt->setParent(textSeg);
                    pt->setPlainText(
                        muse::String::fromStdString(pivotText));
                    score->undoAddElement(pt);
                }
            }

            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1064:branches:1", keyCandidate.hasAssertiveExposure)) {
                prevAssertiveKeyFifths = keyCandidate.keySignatureFifths;
                prevAssertiveMode = keyCandidate.representativeMode;
                prevAssertiveRegionIdx = keyCandidate.representativeRegionIdx;
            }

            ++nextKeyAnnotationIdx;
        }

        // ── Voicing ──────────────────────────────────────────────────────
        int bassPitch = -1;
        std::vector<int> treblePitches;

        auto assignCollectedTonesVoicing = [&]() {
            // Use the actual sounding tones from the score at their original
            // pitches, deduplicated by exact MIDI pitch.  The lowest pitch
            // goes to the bass staff; the rest go to treble.
            std::set<int> seen;
            std::vector<int> uniquePitches;
            for (const auto& tone : region.tones) {
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1084:branches:1", seen.insert(tone.pitch).second)) {
                    uniquePitches.push_back(tone.pitch);
                }
            }

            std::sort(uniquePitches.begin(), uniquePitches.end());

            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1091:branches:1", uniquePitches.empty())) {
                return false;
            }

            bassPitch = uniquePitches.front();
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1096:branches:1", uniquePitches.size() == 1)) {
                treblePitches = { bassPitch + 12 };
                return true;
            }

            treblePitches.assign(uniquePitches.begin() + 1, uniquePitches.end());
            return true;
        };

        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1105:branches:1", useCollectedTones && !region.tones.empty())) {
            assignCollectedTonesVoicing();
        } else {
            // Canonical close-position voicing from the analysis result.
            const ClosePositionVoicing voicing = closePositionVoicing(chord);
            bassPitch = voicing.bassPitch;
            treblePitches = voicing.treblePitches;

            // Sparse shell and monophonic regions can produce a useful chord
            // identity without a canonical close-position voicing. Reuse the
            // actual source tones instead of dropping the region entirely.
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1116:branches:1", bassPitch < 0 && !region.tones.empty())) {
                assignCollectedTonesVoicing();
            }
        }

        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1121:branches:1", bassPitch < 0)) {
            continue;
        }

        // ── Notes ────────────────────────────────────────────────────────
        // Bass: root only.
        addChordChainFromPitches(score, rStart, rEnd, bassTrack,
                                 { bassPitch }, localKeyFifths);

        // Treble: upper-structure chord tones.
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1131:branches:1", !treblePitches.empty())) {
            addChordChainFromPitches(score, rStart, rEnd, trebleTrack,
                                     treblePitches, localKeyFifths);
        }

        // Chord-staff notes are annotation-only — silence them so they don't
        // double the playback of the source staff.
        for (Segment* ps = score->tick2segment(rStart, true, SegmentType::ChordRest);
             ps && ps->tick() < rEnd;
             ps = ps->next1(SegmentType::ChordRest)) {
            for (track_idx_t tr : { trebleTrack, bassTrack }) {
                ChordRest* cr = ps->cr(tr);
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1143:branches:1", !cr || !cr->isChord())) {
                    continue;
                }
                for (Note* n : toChord(cr)->notes()) {
                    n->undoChangeProperty(Pid::PLAY, false);
                }
            }
        }

        // ── Harmony elements ─────────────────────────────────────────────
        Measure* regionMeasure = score->tick2measure(rStart);
        Segment* seg = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1154:branches:1", regionMeasure) ? regionMeasure->undoGetSegment(SegmentType::ChordRest, rStart) : nullptr;
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1155:branches:1", !seg)) {
            continue;
        }

        // Chord symbol above treble — the DISPLAY form via the shared presentation formatter
        // (ChordSymbolFormatter::formatSymbol, the P-strings path; the record arm's chordResult carries
        // the fine class quality's seventh-ness, so this renders "G7"/"Am7"/"Bdim7"). On the record arm
        // a rootless chromatic class (rootPc < 0, e.g. an augmented-sixth) writes NO symbol — matching
        // the batch rootless "" (jointChordSymbol) and the P3a annotation emitter; the legacy arm always
        // has rootPc >= 0, so the guard is inert there (byte-identical).
        const bool writeChordSymbols = !prefs || prefs->chordStaffWriteChordSymbols();
        const ChordSymbolFormatter::Options fmtOpts{ scoreNoteSpelling(score) };
        const std::string symText = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1169:branches:1", writeChordSymbols && passesMinimumDisplayDuration
                                     && (!recordArm || chord.identity.rootPc >= 0))
            ? sanitizeChordTrackSymbolForHarmonyRenderer(
                ChordSymbolFormatter::formatSymbol(chord, localKeyFifths, fmtOpts))
            : "";
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1172:branches:1", !symText.empty())) {
            Harmony* h = Factory::createHarmony(seg);
            h->setTrack(trebleTrack);
            h->setParent(seg);
            h->setHarmonyType(HarmonyType::STANDARD);
            h->setHarmony(muse::String::fromStdString(symText));
            h->afterRead();
            score->undoAddElement(h);
        }

        // Chord function notation stays paired with the visible chord result;
        // confidence gating still applies only to key-dependent key annotations.
        const std::string fnKey = mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1184:branches:1", prefs) ? prefs->chordStaffFunctionNotation() : "roman";
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1185:branches:1", fnKey != "none" && passesMinimumDisplayDuration)) {
            const bool useNashville = (fnKey == "nashville");
            std::string fnText;
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1188:branches:1", useNashville)) {
                // Nashville is a PRESENTATION derivation on BOTH arms (formatNashvilleNumber on the
                // reading — the P-strings path; on the record arm the derived chordResult).
                fnText = ChordSymbolFormatter::formatNashvilleNumber(chord, localKeyFifths);
            } else if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1192:branches:1", recordArm)) {
                // Record arm: the Roman is the record's PUBLISHED numeral (a fact, NOT re-formatted from
                // ChordIdentity — the jointRender form, §5.6/A2), looked up by the region's start tick.
                // The legacy Unknown-quality refinement does not apply (the record's numeral is
                // authoritative); the record's committed-key numeral, no legacy area re-contextualization.
                if (const joint::RecordSegment* rs = joint::noteView(*record, region.startTick).segment; mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1197:branches:1", rs)) {
                    fnText = rs->romanNumeral;
                }
            } else {
                fnText = ChordSymbolFormatter::formatRomanNumeral(chord);
                // Chord-track fallback (legacy): if the standard formatter produced empty text because
                // the chord quality is Unknown (e.g. lone tonic/dominant in Aeolian), force-assign
                // the diatonic quality for the degree and retry.  This is intentionally more
                // aggressive than the status-bar refinement — users want every annotated
                // region on the chord staff to show a Roman numeral.
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1207:branches:1", fnText.empty() && chord.function.degree >= 0 && chord.function.degree <= 6)) {
                    auto refinedChord = chord;
                    mu::notation::internal::forceChordTrackQualityFromKeyContext(refinedChord, localMode);
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1210:branches:1", refinedChord.identity.quality != mu::composing::analysis::ChordQuality::Unknown)) {
                        fnText = ChordSymbolFormatter::formatRomanNumeral(refinedChord);
                    }
                }
            }
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1215:branches:1", !fnText.empty())) {
                Harmony* h = Factory::createHarmony(seg);
                h->setTrack(bassTrack);
                h->setParent(seg);
                h->setHarmonyType(mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1219:branches:1", useNashville) ? HarmonyType::NASHVILLE : HarmonyType::ROMAN);
                h->setHarmony(muse::String::fromStdString(fnText));
                h->afterRead();
                score->undoAddElement(h);
            }
        }

        // Non-diatonic chord marker (borrowed chord / secondary dominant).
        // Only annotate when we can identify the source key; purely chromatic
        // chords that fit no diatonic scale are left without a marker.
        const bool highlightNonDiatonic = !prefs || prefs->chordStaffHighlightNonDiatonic();
        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1230:branches:1", highlightNonDiatonic
            && passesMinimumDisplayDuration
            && allowAssertiveKeyExposure
            && !chord.function.diatonicToKey)) {
            // Borrowed chord source key: find the nearest key (by circle-of-
            // fifths distance) in which all of this chord's quality tones are
            // diatonic.  Check all supported modes across all 15 key signatures.
            using mu::composing::analysis::keyModeTonicName;
            using mu::composing::analysis::keyModeSuffix;
            using mu::composing::analysis::keyModeTonicOffset;
            using mu::composing::analysis::KEY_MODE_COUNT;
            using mu::composing::analysis::keyModeFromIndex;

            bool chordPcs[12] = {};
            for (int pc : mu::composing::analysis::chordTonePitchClasses(chord)) {
                chordPcs[pc % 12] = true;
            }

            int bestFifths = localKeyFifths;
            KeySigMode bestMode = localMode;
            int bestDist = std::numeric_limits<int>::max();

            for (int candidateFifths = -7; candidateFifths <= 7; ++candidateFifths) {
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1253:branches:1", candidateFifths == localKeyFifths)) {
                    continue;
                }
                const int dist = std::abs(candidateFifths - localKeyFifths);
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1257:branches:1", dist >= bestDist)) {
                    continue;
                }
                const int ionianPc = ((candidateFifths * 7) % 12 + 12) % 12;
                for (size_t mi = 0; mi < KEY_MODE_COUNT; ++mi) {
                    // Record arm (C1): the source key is a two-mode key — only Ionian (0) / Aeolian (5).
                    // The exotic-mode enumeration is legacy-arm only (retires with the legacy path; the
                    // published modal reading is the successor fact). Inert on the legacy arm.
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1265:branches:1", recordArm && mi != 0 && mi != 5)) {
                        continue;
                    }
                    const KeySigMode candidateMode = keyModeFromIndex(mi);
                    const int tonicPc = (ionianPc + keyModeTonicOffset(candidateMode)) % 12;
                    const auto& candidateScale = keyModeScaleIntervals(candidateMode);
                    bool scalePcs[12] = {};
                    for (int iv : candidateScale) {
                        scalePcs[(tonicPc + iv) % 12] = true;
                    }
                    bool allIn = true;
                    for (int pc = 0; pc < 12; ++pc) {
                        if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1277:branches:1", chordPcs[pc] && !scalePcs[pc])) { allIn = false; break; }
                    }
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1279:branches:1", !allIn)) {
                        continue;
                    }
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1282:branches:1", dist < bestDist
                        || (dist == bestDist && (mi == 0 || mi == 5)))) {
                        bestDist = dist;
                        bestFifths = candidateFifths;
                        bestMode = keyModeFromIndex(mi);
                    }
                }
            }

            // Only write the marker when a source key was found.
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1292:branches:1", bestDist < std::numeric_limits<int>::max())) {
                // Star above second stave.
                StaffText* ndt = Factory::createStaffText(seg);
                ndt->setTrack(bassTrack);
                ndt->setParent(seg);
                ndt->setPlainText(muse::String(u"\u2605"));  // ★
                score->undoAddElement(ndt);

                // Source key label above second stave (no "from" prefix).
                std::string borrowLabel =
                    std::string(keyModeTonicName(bestFifths, bestMode))
                    + " " + keyModeSuffix(bestMode);
                StaffText* bt = Factory::createStaffText(seg);
                bt->setTrack(bassTrack);
                bt->setParent(seg);
                bt->setPlainText(muse::String::fromStdString(borrowLabel));
                score->undoAddElement(bt);
            }
        }

        anyWritten = true;
    }

    // ── Cadence markers ─────────────────────────────────────────────────────
    const bool writeCadenceMarkers = !prefs || prefs->chordStaffWriteCadenceMarkers();
    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1317:branches:1", writeCadenceMarkers)) {
        const auto cadences = detectCadences(regions, regions.size());
        for (const auto& marker : cadences) {
            const Fraction mTick = Fraction::fromTicks(marker.tick);
            Segment* mSeg = score->tick2segment(mTick, true, SegmentType::ChordRest);
            if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1322:branches:1", !mSeg)) {
                continue;
            }
            StaffText* ct = Factory::createStaffText(mSeg);
            ct->setTrack(bassTrack);
            ct->setParent(mSeg);
            ct->setPlainText(muse::String::fromStdString(marker.label));
            score->undoAddElement(ct);
        }
    }

    // ── Post-populate cleanup: remove residual rests inside chord spans ──────
    // When a triplet region (e.g. 160-tick = Fraction(1,12)) is written via
    // addChordChainFromPitches, Score::makeGap() must remove a larger existing
    // rest to make room.  The "removed too much" branch in makeGap restores the
    // overshoot using toRhythmicDurationList → toDurationList, which cannot
    // represent triplet-derived Fractions (e.g. Fraction(2,3)) exactly.  This
    // leaves a 1–6 tick integer gap that manifests as a Rest segment sitting
    // inside the time span already claimed by the preceding Chord's ticks().
    // Removing these orphan rests restores the invariant that each chord's
    // stored ticks() matches the actual distance to the next segment.
    for (track_idx_t track : { trebleTrack, bassTrack }) {
        for (Measure* m = score->tick2measure(startTick);
             m && m->tick() < endTick;
             m = m->nextMeasure()) {

            // Snapshot all ChordRest elements in this track for this measure.
            std::vector<ChordRest*> elements;
            for (Segment* s = m->first(SegmentType::ChordRest);
                 s; s = s->next(SegmentType::ChordRest)) {
                ChordRest* cr = s->cr(track);
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1353:branches:1", cr)) { elements.push_back(cr); }
            }

            // Remove any rest whose tick falls strictly inside the span of
            // the nearest preceding chord.  Legitimate rests (those that
            // start at or after the preceding chord's end tick) are kept.
            for (size_t i = 0; i < elements.size(); ++i) {
                if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1360:branches:1", !elements[i]->isRest())) { continue; }

                for (int j = static_cast<int>(i) - 1; j >= 0; --j) {
                    ChordRest* prev = elements[j];
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1364:branches:1", !prev->isChord())) { continue; }

                    const Fraction chordEnd = prev->tick() + prev->ticks();
                    if (mu::composing::analysis::audit::fire("src/notation/internal/notationimplodebridge.cpp:1367:branches:1", elements[i]->tick() >= prev->tick()
                        && elements[i]->tick() < chordEnd)) {
                        score->undoRemoveElement(elements[i]);
                    }
                    break; // stop at first preceding chord regardless
                }
            }
        }
    }

    return anyWritten;
}

// Phase 3a: thin wrapper over the unified-pipeline analysis +
// implode-emitter split.  Kept at this signature so existing call sites
// (notationinteraction "Implode to chord staff" action, the implode test
// suite) remain untouched.  Phase 4+ may inline this.
bool populateChordTrack(
    mu::engraving::Score* score,
    const mu::engraving::Fraction& startTick,
    const mu::engraving::Fraction& endTick,
    mu::engraving::staff_idx_t trebleStaffIdx,
    bool useCollectedTones)
{
    using namespace mu::engraving;

    if (!score || endTick <= startTick) {
        return false;
    }
    const staff_idx_t bassStaffIdx = trebleStaffIdx + 1;
    if (bassStaffIdx >= score->nstaves()) {
        return false;
    }

    // Same exclude-set the pre-Phase-3a populateChordTrack used for analysis
    // input — the chord-track staves never feed their own population.
    const std::set<size_t> excludeStaves = {
        static_cast<size_t>(trebleStaffIdx),
        static_cast<size_t>(bassStaffIdx)
    };

    // Record path (default ON, useJointNotationRecord — the production notation analysis since the
    // user-ratified notation switch of 2026-07-27): derive the AnalyzedSection from the joint
    // estimator's whole-score notation record (analyzeSectionFromRecord — the P3a pattern) instead of
    // the legacy Pass-0 stream, then run the SAME implode emitter with the record-arm specifics
    // (Roman = published fact, rootless symbol suppressed, two-mode source keys). A produce failure
    // writes NOTHING (the record IS the surface, A2 — no legacy fallback, #13). Flag OFF -> the legacy
    // path below runs byte-identically.
    static muse::GlobalInject<mu::composing::IComposingAnalysisConfiguration> analysisConfig;
    const mu::composing::IComposingAnalysisConfiguration* analysisPrefs = analysisConfig.get().get();
    if (analysisPrefs && analysisPrefs->useJointNotationRecord()) {
        // OI-204: the record's decode excludes the same chord-track (treble+bass target) staves the
        // legacy analyzeHarmonicRhythm arm below excludes — so re-imploding a populated chord track
        // never feeds the previous run's own notes back into the analysis (arm-for-arm input parity).
        const auto rec = mu::composing::analysis::joint::produceNotationRecord(score, std::string(),
                                                                               excludeStaves);
        if (!rec.ok) {
            return false;
        }
        const auto section = mu::composing::analysis::analyzeSectionFromRecord(
            score, startTick, endTick, excludeStaves, rec.record);
        if (section.regions.empty()) {
            return false;
        }
        return emitImplodedChordTrack(score, section, startTick, endTick,
                                       trebleStaffIdx, useCollectedTones, &rec.record);
    }

    const auto rawRegions = mu::notation::analyzeHarmonicRhythm(
        score, startTick, endTick, excludeStaves,
        mu::notation::HarmonicRegionGranularity::Smoothed);
    auto section = mu::composing::analysis::analyzeSection(score,
                                                          startTick,
                                                          endTick,
                                                          excludeStaves,
                                                          rawRegions);
    return emitImplodedChordTrack(score, section, startTick, endTick,
                                   trebleStaffIdx, useCollectedTones);
}

} // namespace mu::notation
