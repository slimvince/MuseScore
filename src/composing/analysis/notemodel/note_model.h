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
#pragma once

// ── composing/analysis/notemodel ─────────────────────────────────────────────
//
// LAYER 1 — the lossless, annotated NOTE MODEL: the single source of truth for
// "what sounds" in a score.
//
// This module reads the score ONCE and produces, for the whole piece, the set
// of sounding notes — every note annotated with its true (tie-resolved) sounding
// span and the facts downstream layers need, queryable by tick range.
//
// It is deliberately NARROW. It does NOT weight, aggregate to pitch classes,
// pick a bass, slice, or make any key/chord decision. Those are downstream
// layers that derive VIEWS over this model (see engravingbridge/weightedPcView
// and soundingAt). Every later layer annotates or derives over the note model;
// none replaces it.
//
// The two correctness duties that distinguish this from the old tie-blind,
// capped collectors:
//   * TIE RESOLUTION — a tied group is ONE note, onset of the first → release of
//     the last (via the DOM's firstTiedNote/lastTiedNote/playTicksFraction).
//     Exactly one onset per group (kills the old repetition-boost inflation and
//     false onset/attack flags).
//   * TRUE SPANS + OVERLAP QUERY — each note carries its real [onset, release);
//     "what sounds in [t0, t1)" is an overlap query with NO horizon (kills the
//     old 4-whole-note backward cap that dropped long sustains).
//
// COLLECT-AND-ANNOTATE, NEVER DROP: grace, non-playing, invisible, and
// staff-ineligible notes are KEPT and FLAGGED, not discarded. The keep/drop
// decision is an explicit, reversible, downstream step (the views apply the old
// analysis filter; the lossless model retains everything).

#include <array>
#include <cstddef>
#include <cstdint>
#include <map>
#include <set>
#include <vector>

#include "engraving/types/fraction.h"

namespace mu::engraving {
class Measure;
class Note;
class Score;
class Segment;
enum class SegmentType;
}

namespace mu::composing::analysis::notemodel {

// ── the read record (a test instrument; no effect on any result) ──────────────────────────────────
//
// What an analysis request READ of the score, place by place, so that a test can check that a passage
// request touched its own passage only (joint_passage_guard_tests.cpp). Each place that collects notes,
// builds facts or searches bars names the tick of every measure, note, event or entry it reads or makes;
// that counts as touching the measure the tick lies in. Nothing is recorded unless a ReadRecorder is
// alive on the calling thread.
//
// Two lists. A ReadPlace is one place in the code, which must be written to record itself. A SharedRead is a read made
// through the shared score reads below: whoever makes it is recorded, a new place that walks the score included.

/// The places that read the score or a structure built from it.
enum class ReadPlace {
    NoteWalk,          ///< NoteModel: the segments walked for their notes
    TiedChain,         ///< NoteModel: the start of a tied chain, reached by its tie from a note inside the walk
    MarkWalk,          ///< notated marks: the measures walked for their marks
    FactNotes,         ///< fact adapter: the note facts made
    MeterWalk,         ///< fact adapter: the measures read for the metrical grid's meter changes
    GridFill,          ///< fact adapter: the metrical grid's entries made
    BarMap,            ///< fact adapter: the event bar map's entries made
    MeterFields,       ///< fact adapter: the measures read for the meter fields and `multiMeter`
    EventLattice,      ///< fact adapter: the events made
    SpanCut,           ///< the events searched for those of the span asked for
    DecoderInput,      ///< producer: the events and notes handed to the decoder
    BarList,           ///< bounded span: the events read for the list of bars
    BarRange,          ///< bounded span: the events read to find a range of bars
    GrowthSelection,   ///< bounded span: the events read to find the selection's
    ModalReading,      ///< bounded span: the notes the selection's modal reading is counted from
    ToolTable,         ///< tools/batch_analyze --span-study, product mode: the bar table
    ToolKeyList,       ///< tools/batch_analyze --span-study, product mode: the key list
    PointLookup,       ///< a lookup by tick, of one measure, or of the score's first or last one: not a walk
    Count
};

const char* readPlaceName(ReadPlace place);

/// The kinds of read made through the shared score reads (below).
enum class SharedRead {
    Measure,       ///< a measure reached by walking from its neighbor
    Segment,       ///< a segment reached by walking
    Lookup,        ///< one measure found by its tick, or as the score's first or last: counted at that measure's start
    MeterChange,   ///< an entry of the score's time-signature map
    TieBack,       ///< a note before the walk, reached by a tie from one inside it
    TieAhead,      ///< a note after the walk, reached by a tie from one inside it
    LineEnd,       ///< the start or end stored in a text line (a pedal, a tempo line) found by its overlap with the range
    PedalBack,     ///< a Measure, Segment or Lookup made only because a sustain pedal sounds in (PedalLookBack)
    SoundingOnset, ///< the measure at the onset of a sounding note, looked up for the note's beat
    Count
};

const char* sharedReadName(SharedRead kind);

struct ReadRecord {
    struct Place {
        std::set<int> ticks;             ///< every tick touched
        std::uint64_t entries = 0;       ///< entries read or made, over every pass
        std::uint64_t largestPass = 0;   ///< the most of them in one pass
        std::uint64_t pass = 0;          ///< those of the pass in progress
        std::map<const void*, int> items;   ///< SharedRead: the notes or lines read, where the read names one, with a tick
    };
    std::array<Place, static_cast<std::size_t>(ReadPlace::Count)> places;
    std::array<Place, static_cast<std::size_t>(SharedRead::Count)> shared;   ///< no passes

    const Place& at(ReadPlace place) const { return places[static_cast<std::size_t>(place)]; }
    const Place& at(SharedRead kind) const { return shared[static_cast<std::size_t>(kind)]; }
};

/// Records every read of the calling thread while it is alive. Recorders nest: the innermost one records.
class ReadRecorder
{
public:
    ReadRecorder();
    ~ReadRecorder();
    ReadRecorder(const ReadRecorder&) = delete;
    ReadRecorder& operator=(const ReadRecorder&) = delete;

    const ReadRecord& record() const { return m_record; }
    /// The record so far; recording goes on from an empty one.
    ReadRecord take();

private:
    friend void beginReadPass(ReadPlace);
    friend void recordRead(ReadPlace, int);
    friend void recordRead(SharedRead, int, const void*);

    ReadRecord m_record;
    ReadRecorder* m_outer = nullptr;
};

/// A new pass at `place` begins (one build, one search).
void beginReadPass(ReadPlace place);
/// `place` read or made the entry at `tick`.
void recordRead(ReadPlace place, int tick);
/// A shared read touched `tick`, of the note or line `item` where it is one. Called by the shared score reads, and
/// written where the engraving DOM itself does the reading (a tie or a line followed, a key signature looked up).
void recordRead(SharedRead kind, int tick, const void* item = nullptr);
/// `note`'s ties are followed ahead to its chain's last note (Note::lastTiedNote): the notes from `fromTick` on.
void recordTiesAhead(const mu::engraving::Note* note, int fromTick);
/// Whether a recorder is alive on this thread.
bool recordingReads();

/// While it lives, what the shared score reads of this thread walk or look up before `beforeTick` counts as PedalBack: the
/// caller reads that far back for a sustain pedal alone.
class PedalLookBack
{
public:
    explicit PedalLookBack(int beforeTick);
    ~PedalLookBack();
    PedalLookBack(const PedalLookBack&) = delete;
    PedalLookBack& operator=(const PedalLookBack&) = delete;

private:
    int m_outer;
};

// ── the shared score reads ────────────────────────────────────────────────────────────────────────
//
// The ONE way the note model, the notated marks and the joint analysis find a measure or a segment of the score; each
// records itself (SharedRead). A walk names the tick it stops at, and nothing at or past it is handed out. New code
// that walks the score uses these, so that the passage guard sees it.

/// The score's first (last) measure, or null.
const mu::engraving::Measure* firstMeasureOf(const mu::engraving::Score* score);
const mu::engraving::Measure* lastMeasureOf(const mu::engraving::Score* score);
/// The end of the last measure; 0 without one.
int scoreEndTick(const mu::engraving::Score* score);
/// The measure that holds `tick` (Score::tick2measure).
const mu::engraving::Measure* measureAt(const mu::engraving::Score* score, int tick);
/// The measure before `m`, or null.
const mu::engraving::Measure* measureBefore(const mu::engraving::Measure* m);
/// The measure after `m` when it starts before `endTick`, else null.
const mu::engraving::Measure* measureAfter(const mu::engraving::Measure* m, int endTick);
/// The first segment of `type` from the start of `m` on, in it or in a later measure, that starts before `endTick`.
const mu::engraving::Segment* firstSegmentFrom(const mu::engraving::Measure* m, mu::engraving::SegmentType type,
                                               int endTick);
/// The next segment of `type`, in the same measure or a later one, when it starts before `endTick`, else null.
const mu::engraving::Segment* segmentAfter(const mu::engraving::Segment* s, mu::engraving::SegmentType type,
                                           int endTick);

// A single sounding note, tie-resolved, with its true span and annotations.
//
// Ticks are absolute (engraving Fraction::ticks()). The span is half-open
// [onset, release); `duration == release - onset` is the tie-resolved sounding
// length (== Note::playTicksFraction()).
//
// NOTE on a deliberately-absent field: the signed design listed an `isCue` flag,
// but cue-ness is NOT recoverable from the DOM post-import — MusicXML import
// collapses it via `note->setPlay(!cue)`, so a cue note and a user-muted note
// are byte-identical at the DOM level (both `play()==false`, no other
// distinguishing property; the only `cue` concept in the engraving DOM is
// Ornament::cueNoteChord, unrelated). The field is therefore omitted rather than
// fabricated (user decision 2026-06-21; see cc_layer1_impl_report.md). Cue notes
// still behave correctly downstream: `plays==false` already excludes them from
// every analysis view.
struct NoteEvent {
    int  pitch  = 0;     ///< ppitch — MIDI playback pitch (honours ottavas/transpositions).
    int  tpc    = -1;    ///< TPC (0-34, circle-of-fifths spelling). -1 = not provided.
    int  staff  = 0;     ///< Owning staff index (the note's actual track staff, not visual placement).
    int  voice  = 0;     ///< Voice 0..VOICES-1.
    int  onset  = 0;     ///< Tie-resolved onset tick (onset of the first tied note).
    int  release = 0;    ///< Tie-resolved release tick (release of the last tied note).
    int  duration = 0;   ///< release - onset (== Note::playTicksFraction()).
    bool isGrace = false;       ///< Grace note (kept + flagged; attaches to its parent chord's tick).
    bool plays   = true;        ///< Note::play() (false for user-muted AND imported cue notes).
    bool visible = true;        ///< Note::visible().
    bool staffEligible = true;  ///< staffIsEligible() at this note's onset (hidden/drumset/chord-track => false).
};

// A single NOTATED note — the score-notation atom BEFORE tie resolution. The additive L1 publication
// the joint estimator's fact adapter (OI-180 dual path) consumes: NoteEvent above is tie-RESOLVED (a
// tied group collapses into one span), which DISCARDS the per-notated-note onsets/durations, the tie
// structure, and the fermata mark that the joint model's event lattice and emission covariates need
// (music21's note_events extraction reads exactly these notated facts). notatedNotes() republishes
// them losslessly and additively: EVERY notated note is published — tie STARTS and tie CONTINUATIONS
// alike — with its OWN notated span, whether it continues a tie, whether its chord carries a fermata,
// and the index of the tie-resolved NoteEvent it belongs to. Purely additive: NoteEvent and every
// existing view/consumer are byte-identical; nothing here changes the resolved model. Ticks absolute.
//
// The sanctioned dual-path amendment (cowork_prefit_gates.md OI-180, 2026-07-20) added this ADDITIVE
// fact-surface extension to the touchable set precisely so the joint module reads the published facts
// — never a module-private raw score walk (the forbidden raw-source-outside-the-fact-layer defect).
struct NotatedNote {
    int  pitch   = 0;    ///< ppitch — MIDI playback pitch (as NoteEvent::pitch).
    int  tpc     = -1;   ///< TPC (0-34, circle-of-fifths spelling). -1 = not provided.
    int  staff   = 0;    ///< Owning staff index.
    int  voice   = 0;    ///< Voice 0..VOICES-1.
    int  onset   = 0;    ///< This notated note's OWN onset tick (its chord's segment tick).
    int  duration = 0;   ///< This notated note's OWN notated length (Chord::actualTicks) — NOT tie-resolved.
    bool tieContinuation = false;  ///< This note continues a tie begun by an earlier note (Note::tieBack()).
    bool hasFermata = false;       ///< A Fermata is attached to this note's chord (segment annotation at its track).
    bool isGrace = false;          ///< Grace note (kept + flagged).
    bool plays   = true;           ///< Note::play().
    bool visible = true;           ///< Note::visible().
    bool staffEligible = true;     ///< staffIsEligible() at this note's onset.
    int  resolvedIndex = -1;       ///< Index into notes() of the tie-resolved NoteEvent this note belongs to
                                   ///  (the tie-start's event). -1 iff that event is not in the loaded span.
};

// Static query index over an onset-sorted note set.
//
// Built once from a NoteModel's notes (O(N log N)); answers the two range
// queries in O(log N + result) instead of the old O(N) head scan — the fix that
// turns the per-slice query path from O(N²) into O(N log N) at full-act scale.
//
//   * onsetLowerBound(t)  — first index i with onset[i] >= t (binary search over
//     the onset-sorted keys). onsetIn([t0,t1)) is the contiguous block
//     [onsetLowerBound(t0), onsetLowerBound(t1)).
//   * overlapIndices(qHi,t0) — every index i in [0, qHi) with release[i] > t0,
//     emitted in ASCENDING index order. The hard query: a note with onset < t0
//     can still overlap, so the onset bound alone is not enough. Backed by a
//     max-release segment tree over the onset-sorted array — a subtree whose
//     maximum release is <= t0 contains no overlapper and is pruned whole.
//
// The index stores only the onset keys and the release tree (ints) — it does NOT
// alias the NoteEvent storage, so it copies/moves with the model. It assumes the
// notes are onset-sorted ascending (the NoteModel build-order invariant); it does
// not re-sort.
class NoteQueryIndex
{
public:
    /// Build the index from the onset-sorted note set. O(N log N). Safe for N==0.
    void build(const std::vector<NoteEvent>& notes);

    /// First index i with onset[i] >= t (== std::lower_bound on the onset keys).
    int onsetLowerBound(int t) const;

    /// Append, in ascending index order, every i in [0, qHi) with release[i] > t0.
    /// qHi is typically onsetLowerBound(t1). Appends to `out` (does not clear it).
    void overlapIndices(int qHi, int t0, std::vector<int>& out) const;

private:
    /// Segment-tree descent: collect leaves in [0, qHi) whose release > t0.
    void collect(int node, int nodeLo, int nodeHi, int qHi, int t0,
                 std::vector<int>& out) const;

    std::vector<int> m_onsets;     ///< onset keys, ascending (parallel to the notes).
    std::vector<int> m_segMaxRel;  ///< max-release perfect-binary-tree (1-based; leaves at [m_segSize, 2*m_segSize)).
    int m_segSize = 0;             ///< leaf count (power of two), 0 iff empty.
    int m_n = 0;                   ///< number of notes.
};

// The lossless note model for a SELECTION of a score (the whole score is the
// degenerate "selection = score" case).
//
// Construct with build(): either over the whole score (the degenerate, batch
// path — byte-identical to before this API existed) or over a SELECTION span,
// which retains only the notes that sound within the loaded span. The loaded
// span can then be grown by extend() (the bounded-context supplier API — see
// cowork_bounded_context_design.md / cowork_layer1_extend_design.md).
//
// Three spans (cowork_bounded_context_design.md §2):
//   * selection span  — what was asked for; the OUTPUT span (fixed at build).
//   * loaded span      — what is currently held; starts == selection, GROWS by
//     extend() (append-only). selection ⊆ loaded ⊆ score.
//   * score            — the whole piece; the hard outer bound extend() clamps at.
//
// Notes are stored in build order: ascending onset tick, then staff, then voice,
// then chord-note order. The model retains a borrowed pointer to its source Score
// (the derived views need it for beat weights / pedal windows / measure lookups,
// and the interim extend() re-walks it); the Score must outlive the model.
//
// THE WALK IS THE LOADED SPAN'S: build() and extend() read the measures the loaded
// span touches and no others. A note sounding into the span from an earlier measure
// can only be the start of a tied chain, since a written note ends inside its own
// measure; it is reached from its continuation inside the walk, by the tie. extend()
// walks its new loaded span afresh and rebuilds the static index (an incremental one
// is not built): the result is that of a fresh build over the enlarged span. The
// region analyzer and batch_analyze's legacy path use the whole-score build(sc) only;
// extend() is the L1 capability the layers above are written against. It is dormant in
// SUBSTANCE, not unused: callers exist but are gated off on the production path
// (regionanalyzer.cpp:702 behind ReachBackOptions::enabled=false;
// chordslicedecoder.cpp:1387/1393 behind the decoder's enableEdgeExtension;
// textureclassifier.cpp:183/187), so extend() fires 0 times on production — the
// Phase 3 reach-back that turns them on is deferred.
class NoteModel
{
public:
    /// Direction of an extend() — earlier (toward the score start) or later
    /// (toward the score end) in time.
    enum class Direction { Earlier, Later };

    /// Read the WHOLE score ONCE into the lossless note model (the degenerate
    /// selection = score). Walks every staff, voice, and segment (and grace
    /// notes), resolving tied groups into single spans and annotating each note.
    /// Nothing is dropped. Byte-identical to the pre-selection-API behaviour.
    /// Implemented as a thin delegate to the span overload over the full score
    /// span (one walk path).
    static NoteModel build(const mu::engraving::Score* sc);

    /// Build over a SELECTION span [loadedStart, loadedEnd): walks the measures it
    /// touches and retains the notes whose span OVERLAPS the loaded span
    /// (`onset < loadedEnd && release > loadedStart` — this captures notes that
    /// started before loadedStart and sustain into the span). Records the loaded
    /// span and the selection span (== the same range at build time). Ticks.
    static NoteModel build(const mu::engraving::Score* sc, int loadedStart, int loadedEnd);

    /// Grow the LOADED span by `amountTicks` in direction `dir`, clamped at the
    /// score start/end, then re-derive the retained notes (a fresh walk of the
    /// new loaded span) and rebuild the index. Exactly ONE step — does not loop and
    /// never evaluates any stop/convergence condition (the caller's job).
    /// Append-only (never shrinks the loaded span or drops a retained note).
    /// A non-positive amount, or a request for an already-covered span, is a
    /// no-op. Sets boundaryReached() to whether the clamp at the score boundary
    /// was hit this step. Ticks (Architectural Layer 1 is unit-blind).
    void extend(Direction dir, int amountTicks);

    const mu::engraving::Score* score() const { return m_score; }
    const std::vector<NoteEvent>& notes() const { return m_notes; }

    /// The NOTATED notes (tie-UNRESOLVED) whose span overlaps the loaded span — the additive L1 fact
    /// surface (see NotatedNote). Includes tie continuations; each links to its resolved NoteEvent via
    /// resolvedIndex. Build order (ascending onset, then staff/voice/chord-note). Additive: notes()
    /// and every existing consumer are unaffected.
    const std::vector<NotatedNote>& notatedNotes() const { return m_notated; }

    int  loadedStart() const { return m_loadedStart; }
    int  loadedEnd() const { return m_loadedEnd; }
    int  selectionStart() const { return m_selectionStart; }
    int  selectionEnd() const { return m_selectionEnd; }
    /// Structural score bounds — the hard clamps extend() can never pass. A loaded edge
    /// equal to these IS the score boundary (nothing more to load in that direction); a
    /// loaded edge strictly inside them is a selection edge with unloaded context beyond it
    /// (cowork_bounded_context_design.md §2/§3 — "not loaded" vs "score starts/ends here").
    int  scoreStart() const { return m_scoreStart; }
    int  scoreEnd() const { return m_scoreEnd; }
    /// Whether the most recent extend() clamped at the score start/end.
    bool boundaryReached() const { return m_boundaryReached; }

    /// All notes whose span overlaps the half-open range [t0, t1):
    /// `onset < t1 && release > t0`. No horizon. Result preserves build order
    /// (ascending onset, then staff/voice/note).
    std::vector<const NoteEvent*> overlapping(int t0, int t1) const;

    /// All notes whose ONSET lies in the half-open range [t0, t1).
    /// Result preserves build order.
    std::vector<const NoteEvent*> onsetIn(int t0, int t1) const;

private:
    /// Walk the measures of the current loaded span [m_loadedStart, m_loadedEnd),
    /// retain the notes whose span overlaps it, and (re-)build the index. Used by both
    /// build(sc,lo,hi) and extend() — one walk path, no duplication.
    void rebuildForLoadedSpan();

    const mu::engraving::Score* m_score = nullptr;
    std::vector<NoteEvent> m_notes;  ///< Sorted by onset (ascending, stable build order).
    std::vector<NotatedNote> m_notated;  ///< The additive tie-UNRESOLVED notated notes (same build order).
    NoteQueryIndex m_index;          ///< Onset/overlap query index over m_notes (built in build()).

    int  m_loadedStart = 0;          ///< Current loaded-span start tick (grows down via extend Earlier).
    int  m_loadedEnd = 0;            ///< Current loaded-span end tick (grows up via extend Later).
    int  m_selectionStart = 0;       ///< Selection-span start tick (the OUTPUT span; fixed at build).
    int  m_selectionEnd = 0;         ///< Selection-span end tick (fixed at build).
    int  m_scoreStart = 0;           ///< Score start tick — the hard lower clamp for extend().
    int  m_scoreEnd = 0;             ///< Score end tick — the hard upper clamp for extend().
    bool m_boundaryReached = false;  ///< Whether the most recent extend() hit a score boundary.
};

} // namespace mu::composing::analysis::notemodel
