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

#include "note_model.h"

#include <algorithm>
#include <climits>
#include <tuple>
#include <unordered_map>
#include <utility>

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/score.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/staff.h"
#include "engraving/dom/tie.h"

// Reuse the existing staff-eligibility predicate (hidden / drumset / chord-track)
// as a per-note annotation — derived, not duplicated. See design §1/§4.1.
#include "composing/analysis/engravingbridge/regiontonecollector.h"

namespace mu::composing::analysis::notemodel {

// ── the read record ──────────────────────────────────────────────────────────
namespace {
thread_local ReadRecorder* t_recorder = nullptr;
thread_local int t_pedalBefore = INT_MIN;   // PedalLookBack
}

const char* readPlaceName(ReadPlace place)
{
    switch (place) {
    case ReadPlace::NoteWalk: return "note walk";
    case ReadPlace::TiedChain: return "tied chain start";
    case ReadPlace::MarkWalk: return "mark walk";
    case ReadPlace::FactNotes: return "note facts";
    case ReadPlace::MeterWalk: return "meter changes";
    case ReadPlace::GridFill: return "grid entries";
    case ReadPlace::BarMap: return "bar map entries";
    case ReadPlace::MeterFields: return "meter fields";
    case ReadPlace::EventLattice: return "events";
    case ReadPlace::SpanCut: return "span cut";
    case ReadPlace::DecoderInput: return "decoder input";
    case ReadPlace::BarList: return "bar list";
    case ReadPlace::BarRange: return "bar range search";
    case ReadPlace::GrowthSelection: return "selection search";
    case ReadPlace::ModalReading: return "modal reading";
    case ReadPlace::ToolTable: return "tool bar table";
    case ReadPlace::ToolKeyList: return "tool key list";
    case ReadPlace::PointLookup: return "point lookup";
    case ReadPlace::Count: break;
    }
    return "";
}

ReadRecorder::ReadRecorder()
    : m_outer(t_recorder)
{
    t_recorder = this;
}

ReadRecorder::~ReadRecorder()
{
    t_recorder = m_outer;
}

ReadRecord ReadRecorder::take()
{
    return std::exchange(m_record, ReadRecord());
}

void beginReadPass(ReadPlace place)
{
    if (t_recorder) {
        t_recorder->m_record.places[static_cast<std::size_t>(place)].pass = 0;
    }
}

void recordRead(ReadPlace place, int tick)
{
    if (t_recorder) {
        ReadRecord::Place& p = t_recorder->m_record.places[static_cast<std::size_t>(place)];
        p.ticks.insert(tick);
        ++p.entries;
        ++p.pass;
        p.largestPass = std::max(p.largestPass, p.pass);
    }
}

void recordRead(SharedRead kind, int tick, const void* item)
{
    if (t_recorder) {
        ReadRecord::Place& p = t_recorder->m_record.shared[static_cast<std::size_t>(kind)];
        p.ticks.insert(tick);
        ++p.entries;
        if (item) {
            p.items[item] = tick;
        }
    }
}

bool recordingReads()
{
    return t_recorder != nullptr;
}

PedalLookBack::PedalLookBack(int beforeTick)
    : m_outer(std::exchange(t_pedalBefore, beforeTick))
{
}

PedalLookBack::~PedalLookBack()
{
    t_pedalBefore = m_outer;
}

const char* sharedReadName(SharedRead kind)
{
    switch (kind) {
    case SharedRead::Measure: return "walked measure";
    case SharedRead::Segment: return "walked segment";
    case SharedRead::Lookup: return "measure lookup";
    case SharedRead::MeterChange: return "meter change";
    case SharedRead::TieBack: return "tie followed back";
    case SharedRead::TieAhead: return "tie followed ahead";
    case SharedRead::LineEnd: return "line end";
    case SharedRead::PedalBack: return "read back under a pedal";
    case SharedRead::SoundingOnset: return "sounding note's onset";
    case SharedRead::Count: break;
    }
    return "";
}

// ── the shared score reads ───────────────────────────────────────────────────
namespace {
template<typename T>
const T* recorded(SharedRead kind, const T* read)
{
    if (read) {
        const int tick = read->tick().ticks();
        recordRead(tick < t_pedalBefore ? SharedRead::PedalBack : kind, tick);
    }
    return read;
}

// The score's first or last measure: looked up for every request, whatever pedal sounds in.
const mu::engraving::Measure* recordedEnd(const mu::engraving::Measure* m)
{
    if (m) {
        recordRead(SharedRead::Lookup, m->tick().ticks());
    }
    return m;
}
}

const mu::engraving::Measure* firstMeasureOf(const mu::engraving::Score* score)
{
    return recordedEnd(score->firstMeasure());
}

const mu::engraving::Measure* lastMeasureOf(const mu::engraving::Score* score)
{
    return recordedEnd(score->lastMeasure());
}

int scoreEndTick(const mu::engraving::Score* score)
{
    const mu::engraving::Measure* last = lastMeasureOf(score);
    return last ? last->endTick().ticks() : 0;
}

const mu::engraving::Measure* measureAt(const mu::engraving::Score* score, int tick)
{
    return recorded(SharedRead::Lookup, score->tick2measure(mu::engraving::Fraction::fromTicks(tick)));
}

const mu::engraving::Measure* measureBefore(const mu::engraving::Measure* m)
{
    return recorded(SharedRead::Measure, m->prevMeasure());
}

const mu::engraving::Measure* measureAfter(const mu::engraving::Measure* m, int endTick)
{
    const mu::engraving::Measure* next = m->nextMeasure();
    return next && next->tick().ticks() < endTick ? recorded(SharedRead::Measure, next) : nullptr;
}

const mu::engraving::Segment* firstSegmentFrom(const mu::engraving::Measure* m, mu::engraving::SegmentType type,
                                               int endTick)
{
    for (; m; m = measureAfter(m, endTick)) {
        if (const mu::engraving::Segment* s = m->first(type)) {
            return s->tick().ticks() < endTick ? recorded(SharedRead::Segment, s) : nullptr;
        }
    }
    return nullptr;
}

const mu::engraving::Segment* segmentAfter(const mu::engraving::Segment* s, mu::engraving::SegmentType type, int endTick)
{
    const mu::engraving::Segment* next = s->next1(type);
    return next && next->tick().ticks() < endTick ? recorded(SharedRead::Segment, next) : nullptr;
}
// ── end of the shared score reads ───────────────────────────────────────────

namespace {

// The start of a tied chain that sounds into the walk from before it, and its place in the build order.
struct ChainStart {
    const mu::engraving::Note* note = nullptr;
    NoteEvent event;
    // onset, staff, voice, then grace chords before the main chord, each chord's notes in order
    std::tuple<int, int, int, bool, std::size_t, std::size_t> order;
};

template<typename T>
std::size_t indexIn(const std::vector<T*>& items, const T* item)
{
    return static_cast<std::size_t>(std::find(items.begin(), items.end(), item) - items.begin());
}

// The chord whose segment a note's onset is read from: a grace note's parent chord, else its own.
const mu::engraving::Chord* mainChordOf(const mu::engraving::Note* n)
{
    const mu::engraving::Chord* chord = n->chord();
    return chord->isGrace() ? mu::engraving::toChord(chord->explicitParent()) : chord;
}

} // namespace

void recordTiesAhead(const mu::engraving::Note* n, int fromTick)
{
    if (!recordingReads()) {
        return;
    }
    for (const mu::engraving::Note* last = n->lastTiedNote(); n != last && n->tieFor();) {
        n = n->tieFor()->endNote();
        const int tick = mainChordOf(n)->tick().ticks();
        if (tick >= fromTick) {
            recordRead(ReadPlace::TiedChain, tick);
            recordRead(SharedRead::TieAhead, tick, n);
        }
    }
}

namespace {
// Emit one NoteEvent for a (tie-resolved) note. Tie continuations are skipped by
// the caller (they are subsumed into the tie-start note's span).
NoteEvent makeEvent(const mu::engraving::Note* n, int onsetTick, int staff, int voice,
                    bool isGrace, bool staffEligible)
{
    using namespace mu::engraving;
    NoteEvent e;
    e.pitch         = n->ppitch();
    // The concert spelling, matching the sounding pitch above. Note::tpc() is the spelling of the
    // current display (written on a transposing staff unless Concert Pitch is on) — OI-389.
    e.tpc           = n->tpc1();
    e.staff         = staff;
    e.voice         = voice;
    e.onset         = onsetTick;
    // playTicksFraction() returns the tie-resolved sounding length (the chord's
    // own actualTicks() when untied; lastTiedNote.endTick - firstTiedNote.tick
    // across a tied group). It is the DOM's authoritative tie-aware span.
    e.duration      = n->playTicksFraction().ticks();
    e.release       = onsetTick + e.duration;
    e.isGrace       = isGrace;
    e.plays         = n->play();
    e.visible       = n->visible();
    e.staffEligible = staffEligible;
    return e;
}

// Whether a Fermata is attached to this chord — a Segment annotation at the chord's track (music21
// reads the fermata as a note/chord expression; MuseScore stores it as a segment annotation). Applies
// to the whole chord (all its notes), matching music21's per-chord fermata.
bool chordHasFermata(const mu::engraving::Chord* chord)
{
    using namespace mu::engraving;
    const Segment* seg = chord->segment();
    if (!seg) {
        return false;
    }
    for (const EngravingItem* a : seg->annotations()) {
        if (a && a->isFermata() && a->track() == chord->track()) {
            return true;
        }
    }
    return false;
}

// Emit one NotatedNote (the tie-UNRESOLVED atom). Unlike makeEvent, tie continuations are NOT skipped;
// each notated note carries its OWN notated span (Chord::actualTicks), not the tie-resolved span.
// resolvedIndex is filled in a second phase (it needs the whole tie-start->event map).
NotatedNote makeNotatedNote(const mu::engraving::Note* n, int onsetTick, int staff, int voice,
                            bool isGrace, bool staffEligible, bool hasFermata)
{
    using namespace mu::engraving;
    NotatedNote nn;
    nn.pitch          = n->ppitch();
    nn.tpc            = n->tpc1();             // the concert spelling, as makeEvent (OI-389)
    nn.staff          = staff;
    nn.voice          = voice;
    nn.onset          = onsetTick;
    nn.duration       = n->chord()->actualTicks().ticks();   // THIS note's own notated length (not tie-resolved)
    nn.tieContinuation = (n->tieBack() != nullptr);
    nn.hasFermata     = hasFermata;
    nn.isGrace        = isGrace;
    nn.plays          = n->play();
    nn.visible        = n->visible();
    nn.staffEligible  = staffEligible;
    nn.resolvedIndex  = -1;
    return nn;
}

} // namespace

// Structural score bounds (the hard clamps for extend, and the full-score span
// the degenerate build delegates over). [firstMeasure tick, score endTick).
// Returns [0, 0) when there is no score / no measures.
namespace {
std::pair<int, int> scoreSpan(const mu::engraving::Score* sc)
{
    using namespace mu::engraving;
    if (!sc) {
        return { 0, 0 };
    }
    const Measure* firstMeasure = firstMeasureOf(sc);
    if (!firstMeasure) {
        return { 0, 0 };
    }
    return { firstMeasure->tick().ticks(), scoreEndTick(sc) };
}
} // namespace

NoteModel NoteModel::build(const mu::engraving::Score* sc)
{
    // Degenerate selection = whole score. Delegate to the span overload over the
    // full structural span (ONE walk path). Every note's onset lies in
    // [scoreStart, scoreEnd) and its release exceeds scoreStart, so the overlap
    // filter retains everything → byte-identical to the pre-selection-API build.
    const auto [scoreStart, scoreEnd] = scoreSpan(sc);
    return build(sc, scoreStart, scoreEnd);
}

NoteModel NoteModel::build(const mu::engraving::Score* sc, int loadedStart, int loadedEnd)
{
    NoteModel model;
    model.m_score = sc;

    const auto [scoreStart, scoreEnd] = scoreSpan(sc);
    model.m_scoreStart = scoreStart;
    model.m_scoreEnd   = scoreEnd;

    model.m_loadedStart    = loadedStart;
    model.m_loadedEnd      = loadedEnd;
    model.m_selectionStart = loadedStart;  // selection == the build-time loaded span
    model.m_selectionEnd   = loadedEnd;
    model.m_boundaryReached = false;

    model.rebuildForLoadedSpan();
    return model;
}

void NoteModel::rebuildForLoadedSpan()
{
    using namespace mu::engraving;
    namespace ebr = mu::composing::analysis::engravingbridge;

    // The walk covers the measures the loaded span touches; what sounds into it from
    // before them is reached by its ties (below).
    m_notes.clear();
    m_notated.clear();

    const Score* sc = m_score;
    if (!sc) {
        m_index.build(m_notes);
        return;
    }
    const int t0 = m_loadedStart;
    const int t1 = m_loadedEnd;
    if (!firstMeasureOf(sc) || t0 >= m_scoreEnd || t1 <= m_scoreStart) {
        m_index.build(m_notes);   // no measure, or a span outside the score: nothing sounds in it
        return;
    }
    // An empty span still holds what sounds at its tick, so the walk always takes that tick in.
    const int walkEnd = std::max(t1, t0 + 1);
    const Measure* walkFirst = measureAt(sc, std::max(t0, m_scoreStart));
    recordRead(ReadPlace::PointLookup, std::max(t0, m_scoreStart));
    if (!walkFirst) {
        m_index.build(m_notes);
        return;
    }
    const int walkStart = walkFirst->tick().ticks();

    // ADDITIVE notated-note publication (Task B): built ALONGSIDE the tie-resolved NoteEvents in the
    // SAME single walk. `tieStartIdx` maps each tie-START note (the note that owns the resolved
    // NoteEvent) to that event's index; a tie continuation resolves to it in phase 2 (below). The
    // NoteEvent surface itself is byte-identical — the emission below is the same makeEvent + overlap
    // test as before, only re-expressed to also record the tie-start index.
    std::unordered_map<const Note*, int> tieStartIdx;
    std::vector<std::pair<const Note*, NotatedNote> > pendingNotated;
    std::vector<ChainStart> chainStarts;   // those before the walk, each once

    // Retain a note iff its span overlaps [t0, t1): onset < t1 && release > t0.
    // This keeps sustained-in notes (onset < t0, release > t0) for free. The walk
    // order is unchanged, so the retained subsequence preserves build order
    // (ascending onset, staff, voice, chord-note) and stays onset-sorted.
    const auto considerEvent = [&](const Note* n, NoteEvent e) {
        if (e.onset < t1 && e.release > t0) {
            tieStartIdx[n] = static_cast<int>(m_notes.size());
            m_notes.push_back(e);
        }
        recordTiesAhead(n, walkEnd);   // makeEvent read the release at the chain's last note
    };
    // A tie continuation inside the walk: if its chain begins before the walk, take the chain's start.
    const auto considerChain = [&](const Note* n) {
        const Note* start = n->firstTiedNote();
        const Chord* main = mainChordOf(start);
        const int onset = main->tick().ticks();
        if (onset >= walkStart || start->tieBack()) {
            return;   // the walk itself emits it, or it is not a chain's start (as in the walk below)
        }
        if (recordingReads()) {
            while (n != start && n->tieBack()) {
                n = n->tieBack()->startNote();
                if (mainChordOf(n)->tick().ticks() < walkStart) {
                    recordRead(ReadPlace::TiedChain, mainChordOf(n)->tick().ticks());
                    recordRead(SharedRead::TieBack, mainChordOf(n)->tick().ticks(), n);
                }
            }
        }
        if (std::any_of(chainStarts.begin(), chainStarts.end(), [&](const ChainStart& c) { return c.note == start; })) {
            return;
        }
        const Chord* chord = start->chord();
        const int staff = static_cast<int>(track2staff(main->track()));
        const int voice = static_cast<int>(track2voice(main->track()));
        ChainStart c;
        c.note = start;
        c.event = makeEvent(start, onset, staff, voice, chord->isGrace(),
                            ebr::staffIsEligible(sc, static_cast<std::size_t>(staff), main->tick()));
        recordTiesAhead(start, walkEnd);
        c.order = { onset, staff, voice, !chord->isGrace(),
                    chord->isGrace() ? indexIn<Chord>(main->graceNotes(), chord) : 0, indexIn<Note>(chord->notes(), start) };
        if (c.event.onset < t1 && c.event.release > t0) {
            chainStarts.push_back(std::move(c));
        }
    };
    // Notated notes are retained by the SAME overlap test on their OWN notated span (onset..onset+dur).
    const auto considerNotated = [&](const Note* n, NotatedNote nn) {
        if (nn.onset < t1 && nn.onset + nn.duration > t0) {
            pendingNotated.push_back({ n, nn });
        }
    };

    // Walk the ChordRest segments from the first measure of the span to its end
    // (it crosses barlines). For each, walk every staff and voice.
    beginReadPass(ReadPlace::NoteWalk);
    for (const Segment* s = firstSegmentFrom(walkFirst, SegmentType::ChordRest, walkEnd); s;
         s = segmentAfter(s, SegmentType::ChordRest, walkEnd)) {
        const int segTick = s->tick().ticks();
        recordRead(ReadPlace::NoteWalk, segTick);

        for (std::size_t si = 0; si < sc->nstaves(); ++si) {
            // staffEligible is an ANNOTATION computed once per note at its onset
            // tick (hidden/drumset/chord-track). It is NOT a drop — ineligible
            // notes are kept and flagged.
            const bool eligible = ebr::staffIsEligible(sc, si, s->tick());

            for (int v = 0; v < VOICES; ++v) {
                const ChordRest* cr
                    = s->cr(static_cast<track_idx_t>(si) * VOICES + v);
                if (!cr || !cr->isChord()) {
                    continue;  // rests and empty slots contribute no notes
                }
                const Chord* chord = toChord(cr);

                // Grace notes hang off the main chord (not their own segment
                // slot). Keep them, flagged isGrace, attached to the parent
                // chord's tick (so they group with that slice downstream).
                for (const Chord* grace : chord->graceNotes()) {
                    if (!grace) {
                        continue;
                    }
                    const bool graceFerm = chordHasFermata(grace);
                    for (const Note* gn : grace->notes()) {
                        // notated: EVERY note incl. tie continuations
                        considerNotated(gn, makeNotatedNote(gn, segTick, static_cast<int>(si), v,
                                                            true, eligible, graceFerm));
                        if (gn->tieBack()) {
                            considerChain(gn);
                            continue;  // resolved event: continuation subsumed into its tie-start
                        }
                        considerEvent(gn, makeEvent(gn, segTick, static_cast<int>(si), v, true, eligible));
                    }
                }

                // Main chord notes.
                const bool chordFerm = chordHasFermata(chord);
                for (const Note* n : chord->notes()) {
                    considerNotated(n, makeNotatedNote(n, segTick, static_cast<int>(si), v,
                                                       false, eligible, chordFerm));
                    if (n->tieBack()) {
                        // Tie continuation: already represented by the tie-start
                        // note's resolved span. Exactly one onset per tied group.
                        considerChain(n);
                        continue;
                    }
                    considerEvent(n, makeEvent(n, segTick, static_cast<int>(si), v, false, eligible));
                }
            }
        }
    }

    // The chain starts from before the walk go in front: their onsets are all earlier.
    if (!chainStarts.empty()) {
        std::sort(chainStarts.begin(), chainStarts.end(),
                  [](const ChainStart& a, const ChainStart& b) { return a.order < b.order; });
        for (auto& kv : tieStartIdx) {
            kv.second += static_cast<int>(chainStarts.size());
        }
        std::vector<NoteEvent> early;
        early.reserve(chainStarts.size() + m_notes.size());
        for (const ChainStart& c : chainStarts) {
            tieStartIdx[c.note] = static_cast<int>(early.size());
            early.push_back(c.event);
        }
        early.insert(early.end(), m_notes.begin(), m_notes.end());
        m_notes = std::move(early);
    }

    // Phase 2: resolve each notated note's link to its tie-resolved NoteEvent (the event emitted at its
    // tie-start; -1 if that event was not retained in the loaded span). The tie-start is the DOM's own
    // firstTiedNote() — the SAME tie machinery makeEvent's span resolution uses, and cycle-safe against
    // the degenerate/partial-tie structures a hand-rolled tieBack walk would loop on (#6: reuse the DOM
    // tie API, do not re-implement it). Build order is preserved.
    m_notated.reserve(pendingNotated.size());
    for (auto& pn : pendingNotated) {
        const Note* start = pn.first->firstTiedNote();
        const auto it = start ? tieStartIdx.find(start) : tieStartIdx.end();
        pn.second.resolvedIndex = (it != tieStartIdx.end()) ? it->second : -1;
        m_notated.push_back(pn.second);
    }

    m_index.build(m_notes);
}

void NoteModel::extend(Direction dir, int amountTicks)
{
    if (amountTicks <= 0) {
        return;  // nothing requested — pure no-op (state untouched).
    }

    if (dir == Direction::Earlier) {
        int target = m_loadedStart - amountTicks;
        if (target <= m_scoreStart) {
            target = m_scoreStart;
            m_boundaryReached = true;
        } else {
            m_boundaryReached = false;
        }
        if (target == m_loadedStart) {
            return;  // already at the start / nothing new to load — idempotent no-op.
        }
        m_loadedStart = target;
    } else {
        int target = m_loadedEnd + amountTicks;
        if (target >= m_scoreEnd) {
            target = m_scoreEnd;
            m_boundaryReached = true;
        } else {
            m_boundaryReached = false;
        }
        if (target == m_loadedEnd) {
            return;  // already at the end / nothing new to load — idempotent no-op.
        }
        m_loadedEnd = target;
    }

    rebuildForLoadedSpan();
}

// ── NoteQueryIndex ───────────────────────────────────────────────────────────

void NoteQueryIndex::build(const std::vector<NoteEvent>& notes)
{
    m_n = static_cast<int>(notes.size());
    m_onsets.clear();
    m_onsets.reserve(notes.size());
    for (const NoteEvent& e : notes) {
        m_onsets.push_back(e.onset);  // notes are onset-sorted ⇒ m_onsets ascending.
    }

    if (m_n == 0) {
        m_segSize = 0;
        m_segMaxRel.clear();
        return;
    }

    // Perfect binary tree over the smallest power-of-two leaf count >= N. Real
    // leaves carry the note's release; padded leaves carry INT_MIN so they are
    // always pruned (no release > t0 for any t0). Internal node = max of children.
    m_segSize = 1;
    while (m_segSize < m_n) {
        m_segSize <<= 1;
    }
    m_segMaxRel.assign(static_cast<std::size_t>(2) * m_segSize, INT_MIN);
    for (int i = 0; i < m_n; ++i) {
        m_segMaxRel[m_segSize + i] = notes[i].release;
    }
    for (int v = m_segSize - 1; v >= 1; --v) {
        m_segMaxRel[v] = std::max(m_segMaxRel[2 * v], m_segMaxRel[2 * v + 1]);
    }
}

int NoteQueryIndex::onsetLowerBound(int t) const
{
    return static_cast<int>(
        std::lower_bound(m_onsets.begin(), m_onsets.end(), t) - m_onsets.begin());
}

void NoteQueryIndex::overlapIndices(int qHi, int t0, std::vector<int>& out) const
{
    if (qHi <= 0 || m_segSize == 0) {
        return;
    }
    collect(1, 0, m_segSize, qHi, t0, out);
}

void NoteQueryIndex::collect(int node, int nodeLo, int nodeHi, int qHi, int t0,
                             std::vector<int>& out) const
{
    if (nodeLo >= qHi) {
        return;  // node's whole range is beyond the onset prefix [0, qHi).
    }
    if (m_segMaxRel[node] <= t0) {
        return;  // no leaf in this subtree has release > t0 ⇒ none overlaps.
    }
    if (nodeHi - nodeLo == 1) {
        // Reaching a leaf means nodeLo < qHi (first guard) AND its release > t0
        // (second guard) — so it qualifies unconditionally. Padded leaves carry
        // INT_MIN and are pruned above, so nodeLo is always a real index here.
        out.push_back(nodeLo);
        return;
    }
    const int mid = (nodeLo + nodeHi) / 2;
    collect(2 * node, nodeLo, mid, qHi, t0, out);          // left first ⇒ ascending order.
    collect(2 * node + 1, mid, nodeHi, qHi, t0, out);
}

std::vector<const NoteEvent*> NoteModel::overlapping(int t0, int t1) const
{
    std::vector<const NoteEvent*> out;
    if (t1 <= t0 || m_notes.empty()) {
        return out;
    }
    // A note overlaps [t0, t1) iff onset < t1 && release > t0. The onset bound is
    // the prefix [0, qHi) (qHi = first onset >= t1); within it the release filter
    // is answered by the max-release segment tree. Indices come back ascending,
    // so the result preserves build order — byte-identical to the old head scan.
    const int qHi = m_index.onsetLowerBound(t1);
    std::vector<int> idx;
    m_index.overlapIndices(qHi, t0, idx);
    out.reserve(idx.size());
    for (int i : idx) {
        out.push_back(&m_notes[i]);
    }
    return out;
}

std::vector<const NoteEvent*> NoteModel::onsetIn(int t0, int t1) const
{
    std::vector<const NoteEvent*> out;
    if (t1 <= t0 || m_notes.empty()) {
        return out;
    }
    // Onsets are sorted ascending: the notes whose onset lies in [t0, t1) form the
    // contiguous block [lower_bound(t0), lower_bound(t1)) — preserving build order.
    const int lo = m_index.onsetLowerBound(t0);
    const int hi = m_index.onsetLowerBound(t1);
    out.reserve(static_cast<std::size_t>(hi - lo));
    for (int i = lo; i < hi; ++i) {
        out.push_back(&m_notes[i]);
    }
    return out;
}

} // namespace mu::composing::analysis::notemodel
