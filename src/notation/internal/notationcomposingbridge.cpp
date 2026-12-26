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
// Implements the bridge functions declared in notationcomposingbridge.h.  Shared
// engraving helpers live in notationcomposingbridgehelpers.cpp.

#include "notationcomposingbridge.h"
#include "notationanalysisinternal.h"
#include "notationcomposingbridgehelpers.h"

#include <algorithm>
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
#include "engraving/editing/undo.h"          // UndoStack::hasActiveCommand (the note seam's record cache)
#include "engraving/types/constants.h"

#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/chord/chordsymbolformatter.h"
#include "composing/analysis/key/keymodeanalyzer.h"
#include "composing/analysis/section/sectioncadencedetection.h"
#include "composing/analysis/section/sectionrecordadapter.h"   // analyzeSectionFromRecord / regionFromRecordSegment (record path)
#include "composing/analysis/joint/jointnotationproducer.h"    // produceNotationRecord / noteView / NotationRecord
#include "composing/analysis/joint/jointboundedspan.h"         // produceBoundedNotationRecord (the status bar's request)
#include "composing/analysis/joint/jointdecoder.h"             // ChordCache (the note seam resolves alternatives)
#include "composing/icomposinganalysisconfiguration.h"
#include "modularity/ioc.h"

using namespace mu::engraving;
using mu::notation::internal::isChordTrackStaff;
using mu::notation::internal::chordTrackExcludeStaves;
using mu::notation::internal::scoreNoteSpelling;
using mu::composing::analysis::detectCadences;
using mu::composing::analysis::detectPivotChords;

namespace mu::notation {

// The note-seam builder (notation output-surface contract §1 seam 2): the note seam is a
// VIEW into the whole-score joint notation record (noteView) — NOT a second computation (#6). Fills
// NoteHarmonicContext from the record's published facts via the SHARED per-segment mapping
// (regionFromRecordSegment -> chordResultFromRecordSegment for chordResults[0] + recordAlternatives for
// [1..], content-score ranked). keyConfidence carries the RAW §3.3 key-axis gap (nats), NO [0,1] remap.
// An out-of-span tick -> an EMPTY context (no chordResults; the record IS the surface, A2). Pedal
// suspends (chordResultFromRecordSegment leaves isPedalPoint false; OI-194); temporalExtensions stays
// default (read by the snapshot tests only).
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
    ctx.wasRegional   = true;                                        // always: read by tests only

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
// analyzeHarmonicContextAtTick is a view into the whole-score joint notation record, and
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
// Limit: an edit made with no command open, which
// UndoStack::pushAndPerform performs directly ("this can happen for layout() outside of a command
// (load)", undo.cpp), or with the undo stack locked and no command open (MasterNotation::setupNewScore, on
// a new score), is sent on no channel, and a record held from before it is served until the next
// notification or flush.
// Single-threaded (UI thread). Made once and never destroyed, so no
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

// ── harmonicAnnotation ──────────────────────────────────────────────────────

namespace mu::notation {

// The reading at a tick, for the context menu, "Tune as" and the harmony writes (the status bar analyzes the
// note's passage instead: harmonicAnnotation, below). It is a VIEW into the whole-score joint notation record
// (contract §1 seam 2): take the record from the note seam's record cache (noteSeamRecord, OI-387) and look up
// `tick`. One whole-score produce per score edit, served to every later query on the same score state, and a
// fresh produce on every query while a command is open. A produce failure returns an EMPTY context and is not
// cached (no partial — the record is the surface, A2/#13).
NoteHarmonicContext analyzeHarmonicContextAtTick(const mu::engraving::Score* score,
                                                 const mu::engraving::Fraction& tick,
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

    // OI-204: the record's decode excludes the chord-track staves the caller names.
    const std::shared_ptr<const mu::composing::analysis::joint::NotationRecord> rec =
        noteSeamRecord(score, excludeStaves);
    if (!rec) {
        return {};
    }
    return buildNoteContextFromRecord(*rec, tick);
}

// Production lifecycle flush — called by Notation::setScore() on every score install. Drops the note seam's
// record cache (noteSeamRecord) and its channel subscription.
void clearHarmonicDecodeCache()
{
    noteSeamRecordCache().drop();
}

void clearHarmonicDecodeCacheForTesting()
{
    noteSeamRecordCache().drop();
}

// The status bar's reading of a selected note: the record of the note's own passage. The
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

    const NoteHarmonicContext context = noteContextFromPassage(note, *prefs);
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

    // chordResults[0] is the committed reading; the alternatives follow, best first.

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

    if (!keyStr.empty()) {
        return headed + " in key: " + keyStr;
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

    return analyzeHarmonicContextAtTick(sc, tick, excludeStaves);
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

    return analyzeHarmonicContextAtTick(sc, rest->tick(), excludeStaves);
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

// The per-region Roman strings are the record's DERIVED FACTS (jointRender form — §5.6 formatter
// continuity, #6), looked up by the region's start tick; the chord symbol and the Nashville number are
// presentation derivations of the committed reading. Every other concern (the key-area brackets,
// cadence/pivot detection, the min-duration gate, the per-staff write) runs on the record-derived
// AnalyzedSection.
void emitHarmonicAnnotations(mu::engraving::Score* score,
                             const mu::composing::analysis::AnalyzedSection& section,
                             const EmitAnnotationOptions& options,
                             const mu::composing::analysis::joint::NotationRecord& record)
{
    using namespace mu::engraving;
    using mu::composing::analysis::AnalyzedRegion;
    using mu::composing::analysis::KeyArea;
    using mu::composing::analysis::KeySigMode;
    using mu::composing::analysis::ChordQuality;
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

        // annotationResult: the region's committed reading. Its isPedalPoint is false (the pedal block
        // below never fires; OI-194).
        mu::composing::analysis::ChordAnalysisResult annotationResult = region.chordResult;

        std::string romanText;
        // The Roman numeral is the record's PUBLISHED derived fact (jointRender form — §3.2 / §5.6
        // formatter continuity, #6), looked up by the region's start tick: the segment's OWN
        // committed-key numeral (A commits a coherent per-segment key sequence). The Roman stays a
        // PUBLISHED FACT, not a presentation derivation.
        if (const mu::composing::analysis::joint::RecordSegment* rs =
                mu::composing::analysis::joint::noteView(record, region.startTick).segment) {
            romanText = options.writeRomanNumerals ? rs->romanNumeral : std::string();
        }
        // The DISPLAY chord symbol is a PRESENTATION derivation (ratified D2 ruling + contract §3.3
        // amendment — display renderings are presentation, facts are published): the idiomatic,
        // spelling-aware symbol ("G7"/"Am7"/"Bdim7") derived from the record's committed reading
        // (annotationResult == region.chordResult, its class-quality carriage — seventh-ness —
        // completed in analyzeSectionFromRecord) via the SAME shared presentation formatter the
        // status bar uses (ChordSymbolFormatter::formatSymbol; #6), not the record's GRADING-form
        // chordSymbol ("GDom7"), which stays on the record. A rootless chromatic class (rootPc < 0)
        // renders no symbol, matching the batch render's rootless "" (jointChordSymbol).
        const FormattedChordResult fmt = formatChordResultForStatusBar(score, annotationResult, perRegionFifths);
        const std::string symText = (options.writeChordSymbols && annotationResult.identity.rootPc >= 0)
                                    ? fmt.symbol : std::string();
        // The Nashville number is a PRESENTATION derivation too (ratified §3.3 amendment): the shared
        // ChordSymbolFormatter::formatNashvilleNumber (via formatChordResultForStatusBar) renders it
        // from the record's committed reading — degree (recordFunctionDegree) + quality/seventh + bass
        // role + key — with NO second formatter (#6) and NO jointRenderNashville published on the
        // record. A non-diatonic degree is written "?".
        const std::string nashvilleText = options.writeNashvilleNumbers ? fmt.nashville : std::string();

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
        // This NEVER fires — analyzeSectionFromRecord sets isPedalPoint = false (the
        // pedal fact SUSPENDS; it re-expresses from the voice-independent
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

// Phase 3b: thin wrapper over the record-derived section + emitter split.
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

    // Derive the AnalyzedSection from the joint estimator's whole-score notation record and emit the
    // record's derived strings (§5.6, A2 — the record IS the surface). analyzeSectionFromRecord windows
    // the whole-score record to [startTick, lookaheadEndTick). A produce failure writes NOTHING (#13 no
    // silent partial). OI-204: the record's decode excludes the chord-track staves.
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
    emitHarmonicAnnotations(score, section, options, rec.record);
}

} // namespace mu::notation
