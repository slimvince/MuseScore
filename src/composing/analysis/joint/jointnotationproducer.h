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

#ifndef MU_COMPOSING_ANALYSIS_JOINT_JOINTNOTATIONPRODUCER_H
#define MU_COMPOSING_ANALYSIS_JOINT_JOINTNOTATIONPRODUCER_H

#include <optional>
#include <set>
#include <string>
#include <vector>

#include "jointfactadapter.h"      // AnalysisSpan (what a request asks for)
#include "jointnotationrecord.h"   // NotationRecord / RecordSegment / SegmentSlice / Piece
#include <cstdint>

namespace mu::engraving {
class Score;
}

// ── The record-producing entry + the two seam views (notation output-surface contract §1) ──────────
//
// This is the PRODUCER side of the two §1 seams: the one-call score->record entry, plus the span view
// and the note view that READ the produced record. It composes ONLY already-delivered, established
// parts (buildAdapterFacts + the embedded tables/adapter/weights + decodePiece + assembleNotationRecord,
// which itself attaches the §3.3 slice) — no inference, no new derivation. The consumer side (the
// re-plumbed notation consumers) was the SEAMS PART 2 dispatch, and it LANDED: since the
// user-ratified notation switch (2026-07-27) the notation bridges call this producer and
// useJointNotationRecord defaults TRUE, so the producer and both views are LIVE on the in-app
// notation path.
//
// Spec: cowork_notation_output_contract.md §1 (the two seams) + §3 (the record); the producer chain is
// the same as tools/batch_analyze --joint-inference's decode + assembleNotationRecord.

namespace mu::composing::analysis::joint {

// The result of producing a notation record: either the full record (ok == true) or an unambiguous
// FAILURE (ok == false, `error` set) — returned when the fact adapter cannot extract the score
// (AdapterFacts.ok == false, e.g. a null score). NEVER a partial record, NEVER a silent fallback (#13):
// a consumer must branch on `ok` before reading `record`.
struct NotationRecordResult {
    bool ok = false;
    std::string error;          ///< human-readable cause, set iff !ok
    NotationRecord record;      ///< valid iff ok
};

/// How many WHOLE-SCORE requests the score overload of produceNotationRecord below has received in this process
/// (span AnalysisSpan::wholeScore(); a tick-range request is not counted here, whatever it covers): a test-visible
/// count (the fix plan's run 1, OI-386 and OI-387). Monotonic; never reset; no effect on a result.
std::uint64_t notationRecordProduceCount();

/// The same count for the TICK-RANGE requests (span AnalysisSpan::ticks(...)). A request is counted in exactly one
/// of the two, also when it fails.
std::uint64_t notationRecordSpanProduceCount();

/// The seams' one-call PRODUCER: score in -> record out. buildAdapterFacts (the L1 published-fact
/// surface) -> the compiled-in EMBEDDED tables/adapter + the SELECTED weight vector (ratified Decision
/// D1) -> decodePiece (§5 total order, seg_cap 4) -> computePosteriorSlice (inside assembleNotationRecord)
/// -> the §3.1–§3.4 record. ONE decode of the span asked for; deterministic (§5); NO caching in this
/// increment (a cache is a later, measured concern — #17's funnel, not built speculatively). Returns an
/// unambiguous FAILURE when the adapter cannot extract the score (never a partial record).
///
/// `span` is what the request asks for, and every caller states it (AnalysisSpan has no default):
///   * AnalysisSpan::wholeScore() decodes the whole score's facts.
///   * AnalysisSpan::ticks(start, end) decodes only the events that overlap [start, end), with the notes that
///     sound into the first of them, from facts read in the range's own measures and the one on each side
///     (buildAdapterFacts with the span), never from the whole score; `sigFifths` and `declaredMode` are the
///     score's initial ones, and their prior applies only when `start` lies in the score's first measure.
///     An event (a stretch between two consecutive note onsets or releases) is never split, so when an edge
///     falls inside one, the record reaches to that event's own edge; `spanStartTick` and `spanEndTick` say
///     what was decoded, and the record's event indices (EventBassFact::eventIndex) count the decoded events,
///     not the score's. A range from the first measure over every event gives the whole score's record. A range
///     with no event in it (only rests) gives an ok record with no segment; an empty or inverted range
///     (start >= end) is a FAILURE.
///
/// `excludeStaves` (OI-204) is forwarded to buildAdapterFacts as INPUT-SCOPING: the named staves'
/// notes never enter the decode's fact surface. Each notation seam passes the SAME chord-track exclude
/// set its legacy arm passes (arm-for-arm input parity), so a populated chord track's own notes are
/// never re-analyzed. The EMPTY set (the default; the batch/corpus path) skips nothing -> byte-identical.
NotationRecordResult produceNotationRecord(const mu::engraving::Score* score, const std::string& stem,
                                           const AnalysisSpan& span, const std::set<size_t>& excludeStaves = {});

/// A tick-range request whose facts are read already (buildAdapterFacts with the range): the decode and the record,
/// counted as the tick-range request it is. Facts that are not ok give the FAILURE that request gives.
NotationRecordResult produceSpanRecord(const AdapterFacts& spanFacts);

/// The facts->record CORE of the producer (the above minus buildAdapterFacts): a prepared decode Piece
/// + its prior inputs (`sigFifths`/`declaredMode`) -> the record. Loads the embedded production
/// tables/adapter/weights, decodes ONCE, assembles. `piece.stem` labels the record. Shared by the
/// score overload; also the establishment seam (exercised on the committed note_events pieces, where the
/// score-reading half is separately established by the input-parity drivers). `atScoreStart` as for decodePiece.
NotationRecordResult produceNotationRecord(const Piece& piece, std::optional<int> sigFifths,
                                           const std::string& declaredMode, bool atScoreStart = true);

/// §1 seam 1 — the SPAN VIEW: the record segments intersecting [startTick, endTick), in segment order.
/// A pure view (NO recompute, #6): a segment is included iff it OVERLAPS the span
/// (seg.startTick < endTick && seg.endTick > startTick). An empty span (startTick >= endTick) selects
/// nothing. Returned as indices into `rec.segments` (and, lock-step, `rec.slices`); the §3.1 piece block
/// is the record's own fields (`rec.spanStartTick`/`spanEndTick`/`sigFifths`/`declaredMode`/`provenance`).
std::vector<int> spanViewSegments(const NotationRecord& rec, int startTick, int endTick);

/// §1 seam 2 — the NOTE VIEW: the record segment CONTAINING `tick` (seg.startTick <= tick < seg.endTick
/// — a tick on a segment boundary belongs to the segment it STARTS), resolving the committed reading,
/// the derived facts (`segment`), and the §3.3 group (i) slice (`slice`) — the display-ready answer,
/// NO recompute (#6: a lookup into the record). `found` is false when `tick` is outside the analyzed
/// span; then `segment`/`slice` are null and `segmentIndex` is -1.
struct NoteView {
    bool found = false;
    int segmentIndex = -1;
    const RecordSegment* segment = nullptr;   ///< &rec.segments[segmentIndex] when found
    const SegmentSlice* slice = nullptr;      ///< &rec.slices[segmentIndex] when found (null if the
                                              ///< record carries no slice at that index)
};
NoteView noteView(const NotationRecord& rec, int tick);

} // namespace mu::composing::analysis::joint

#endif // MU_COMPOSING_ANALYSIS_JOINT_JOINTNOTATIONPRODUCER_H
