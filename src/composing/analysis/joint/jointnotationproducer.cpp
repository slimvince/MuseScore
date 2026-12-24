/*
 * SPDX-License-Identifier: GPL-3.0-only
 * MuseScore-Studio-CLA-applies
 *
 * MuseScore Studio
 * Music Composition & Notation
 *
 * Copyright (C) 2026 MuseScore Limited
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

#include "jointnotationproducer.h"

#include "jointfactadapter.h"   // buildAdapterFacts / AdapterFacts (the score -> facts step)
#include "jointweights.h"       // selectedWeights / WeightVector (the SELECTED production vector)
#include "composing/analysis/notemodel/note_model.h"   // the read record (a test instrument)
#include <atomic>
// JointTables / Vocabulary / ChordCache / FittedAdapter / decodePiece come via jointnotationrecord.h
// (-> jointdecoder.h / jointadapter.h / jointtables.h). assembleNotationRecord is declared there too.

namespace mu::composing::analysis::joint {
namespace nm = mu::composing::analysis::notemodel;

NotationRecordResult produceNotationRecord(const Piece& piece, std::optional<int> sigFifths,
                                           const std::string& declaredMode)
{
    NotationRecordResult res;

    // The PRODUCTION fitted values (ratified Decision D1): the compiled-in EMBEDDED tables + adapter +
    // the SELECTED weight vector — byte-identical to the committed tools/joint_estimator artifacts. No
    // filesystem read, no caching: loaded fresh per call (a shared/cached loader is a later, measured
    // concern, not built speculatively — #17's funnel; this increment is dormant).
    JointTables tables = JointTables::loadEmbedded("all");
    if (!tables.loaded) {
        res.error = "embedded tables load failed: " + tables.error;
        return res;
    }
    Vocabulary vocab(tables);
    ChordCache cache;
    const WeightVector selected = selectedWeights();
    FittedAdapter adapter = FittedAdapter::loadEmbedded(selected);
    if (!adapter.loaded()) {
        res.error = "embedded adapter load failed: " + adapter.error();
        return res;
    }

    // ONE decode of `piece` (§5 total order, seg_cap 4); then the record assembly, which attaches the
    // §3.3 posterior slice (it re-scores the committed spans; it does NOT re-decode). Deterministic.
    const DecodeResult r = decodePiece(piece, adapter, vocab, cache, 4, sigFifths, declaredMode);
    res.record = assembleNotationRecord(piece, r, sigFifths, declaredMode, adapter, vocab, cache);
    res.ok = true;
    return res;
}

namespace {
std::atomic<std::uint64_t> s_produceCount { 0 };
std::atomic<std::uint64_t> s_spanProduceCount { 0 };

// The events of `p` that overlap [startTick, endTick), as the half-open index range [lo, hi); lo == hi when
// there is none. The events are disjoint and in ascending order, so the overlapping ones are consecutive.
void eventsOverlapping(const Piece& p, int startTick, int endTick, int& lo, int& hi)
{
    const int n = static_cast<int>(p.events.size());
    nm::beginReadPass(nm::ReadPlace::SpanCut);
    const auto eventAt = [&](int e) -> const EventRec& {
        nm::recordRead(nm::ReadPlace::SpanCut, p.events[static_cast<size_t>(e)].start);
        return p.events[static_cast<size_t>(e)];
    };
    lo = 0;
    while (lo < n && eventAt(lo).end <= startTick) {
        ++lo;
    }
    hi = lo;
    while (hi < n && eventAt(hi).start < endTick) {
        ++hi;
    }
}

// The decode of a request on a score; what it hands to the decoder is recorded.
NotationRecordResult decodeRequest(const Piece& piece, const AdapterFacts& fx)
{
    nm::beginReadPass(nm::ReadPlace::DecoderInput);
    for (const EventRec& e : piece.events) {
        nm::recordRead(nm::ReadPlace::DecoderInput, e.start);
    }
    for (const NoteRec& n : piece.notes) {
        nm::recordRead(nm::ReadPlace::DecoderInput, n.onset);
    }
    return produceNotationRecord(piece, fx.sigFifths, fx.declaredMode);
}
}

std::uint64_t notationRecordProduceCount()
{
    return s_produceCount.load(std::memory_order_relaxed);
}

std::uint64_t notationRecordSpanProduceCount()
{
    return s_spanProduceCount.load(std::memory_order_relaxed);
}

NotationRecordResult produceNotationRecord(const mu::engraving::Score* score, const std::string& stem,
                                           const AnalysisSpan& span, const std::set<size_t>& excludeStaves)
{
    (span.isWholeScore() ? s_produceCount : s_spanProduceCount).fetch_add(1, std::memory_order_relaxed);
    NotationRecordResult res;
    if (!span.isWholeScore() && span.startTick() >= span.endTick()) {
        res.error = "empty span: [" + std::to_string(span.startTick()) + ", " + std::to_string(span.endTick()) + ")";
        return res;
    }
    const AdapterFacts fx = buildAdapterFacts(score, stem, excludeStaves);
    if (!fx.ok) {
        // The adapter could not extract the score (e.g. a null score): an unambiguous FAILURE, never a
        // partial record, never a silent fallback to anything (#13). The caller branches on `ok`.
        res.error = "adapter extraction failed: " + fx.error;
        return res;
    }
    if (!span.isWholeScore()) {
        int lo = 0;
        int hi = 0;
        eventsOverlapping(fx.piece, span.startTick(), span.endTick(), lo, hi);
        if (lo > 0 || hi < static_cast<int>(fx.piece.events.size())) {
            return decodeRequest(subPieceOfEvents(fx.piece, lo, hi), fx);
        }
    }
    return decodeRequest(fx.piece, fx);
}

std::vector<int> spanViewSegments(const NotationRecord& rec, int startTick, int endTick)
{
    std::vector<int> out;
    if (startTick >= endTick) {
        return out;   // an empty (or inverted) span selects nothing
    }
    for (int i = 0; i < static_cast<int>(rec.segments.size()); ++i) {
        const RecordSegment& s = rec.segments[i];
        if (s.startTick < endTick && s.endTick > startTick) {   // overlap
            out.push_back(i);
        }
    }
    return out;
}

NoteView noteView(const NotationRecord& rec, int tick)
{
    NoteView v;
    for (int i = 0; i < static_cast<int>(rec.segments.size()); ++i) {
        const RecordSegment& s = rec.segments[i];
        if (s.startTick <= tick && tick < s.endTick) {   // containing segment; a boundary tick belongs
            v.found = true;                              // to the segment it STARTS (half-open [start,end))
            v.segmentIndex = i;
            v.segment = &s;
            v.slice = (i < static_cast<int>(rec.slices.size())) ? &rec.slices[i] : nullptr;
            return v;
        }
    }
    return v;   // `tick` is outside the analyzed span
}

} // namespace mu::composing::analysis::joint
