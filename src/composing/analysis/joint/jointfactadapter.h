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

#ifndef MU_COMPOSING_ANALYSIS_JOINT_JOINTFACTADAPTER_H
#define MU_COMPOSING_ANALYSIS_JOINT_JOINTFACTADAPTER_H

#include <optional>
#include <set>
#include <string>
#include <vector>

#include "jointdecoder.h"   // Piece / NoteRec / EventRec
#include "composing/analysis/engravingbridge/regiontonecollector.h"   // SoundingNotes

namespace mu::engraving {
class Score;
}

// ── The joint estimator's FACT ADAPTER (score -> Piece) ──────────────────────────────────────────
//
// This is the "score -> facts" build step the --joint-decode-corpus driver comment names as separate.
// It builds the decoder's inputs from the L1 PUBLISHED fact surface — the note model's notatedNotes()
// tie-UNRESOLVED atoms (Task B) — plus the score's STRUCTURAL facts (measure layout, initial key
// signature/mode, meter). It NEVER re-walks the note DOM: every note fact is read through
// notemodel::NoteModel::notatedNotes(); the only score reads are the metric layout (measures/ticks),
// the initial KeySigEvent (signature fifths + declared mode — the OI-180-listed adapter inputs), and
// the time signature map. There is no L1 publication of the measure/meter/signature structure, so those
// structural facts are read from the Score directly (reported in the include-closure audit). A
// module-private RAW-NOTE walk stays forbidden (OI-180); this reads the published notated notes.
//
// It is the C++ counterpart of the music21 extraction tools/joint_estimator/gen_note_events.py, and
// the two-readers-agree "input parity" establishment (gen_input_parity.py) grades the adapter's facts
// against the committed note_events.json field by field, enumerating any divergence by class.
//
// Field derivations (matching gen_note_events.py exactly):
//   note.onset  = notatedNote.onset (segment tick, 480/quarter — == music21 round(offset*480))
//   note.dur    = notatedNote.duration (Chord::actualTicks — the NOTATED, tie-unresolved length)
//   note.pc     = pitch % 12;   note.midi = pitch (ppitch)
//   note.lof    = tpc - Tpc::TPC_C   (line-of-fifths, C=0; == music21 step_lof + 7*alter)
//   note.part   = index of the note's staff's Part among score->parts() (== music21 part index)
//   note.measure= music21 measure number (leading pickup = 0, then 1,2,3,...)
//   note.beat   = music21 native .beat (1-indexed quarter-beat; PADDED for the leading pickup)
//   note.mc     = glt._beat_class(beat, n_quarter)
//   note.ap/dp  = melodic step/leap/none vs the temporally-adjacent same-PART note (gen_note_events._melodic)
//   note.tied   = notatedNote.tieContinuation (Note::tieBack != null == music21 tie.type in stop/continue)
//   note.ferm   = notatedNote.hasFermata
// Grace notes (music21 skips dur<=0) are excluded. The event lattice + per-event facts match
// gen_note_events.extract_stem exactly (minimal Pardo-Birmingham segments over notated onsets/offsets).
//
// DORMANT (no production consumer). Spec: cowork_joint_estimator_factorization.md §1; gen_note_events.py.

namespace mu::composing::analysis::joint {

// WHAT A PASSAGE READS. The facts of a tick range are built from the range's measures, the measure before (for a
// note's approach) and the downbeat of the measure after (for its departure), never from the whole score; the whole
// score is the same read over all its measures. What does not lie in those measures is looked up, not walked: the
// score's first measure (its pickup and first time signature) and its last one, the initial key signature, the list
// of time-signature changes, and the measure at a given tick. Bar numbers and metric classes follow from these: a
// bar's number is computed from the pickup's length and the changes of meter, not counted from the score's start.
// One bounded exception, for `sounding` alone: the measures back to the start of a sustain pedal held into the range.

struct AdapterFacts {
    bool ok = false;
    std::string error;

    Piece piece;                          ///< notes/events populated + prepare() called.

    /// Not decode input: every note of the note model `piece` was made from, less the excluded staves', and the
    /// sustain-pedal spans of the request's measures. For a range that starts under a pedal, the notes struck since that
    /// pedal's start too, at most engravingbridge::kPedalTailLookBackTicks before the range's first measure.
    engravingbridge::SoundingNotes sounding;
    std::optional<int> meterBeats;        ///< first time-signature numerator (music21 _time_signature).
    std::optional<int> meterBeatType;     ///< first time-signature denominator.
    bool multiMeter = false;              ///< more than one distinct time signature.

    std::optional<int> sigFifths;         ///< initial key-signature fifths (read_xml_header init_fifths).
    std::string declaredMode;             ///< "major" | "minor" | "" (read_xml_header declared_mode).

    /// The request starts in the score's first measure (a pickup, if there is one): only then does the decode begin
    /// where the notated opening stands, and only then does the prior of `sigFifths` and `declaredMode` apply (D-450).
    bool startsInFirstMeasure = false;

    /// The request took in the score's first (last) measure, and no event of the score lies before (after) its own.
    bool reachesStart = false;
    bool reachesEnd = false;
};

/// What an analysis request asks for: the WHOLE SCORE, asked for by name, or the ticks [startTick, endTick).
/// Every request states it: there is no default constructor, so neither an omitted argument nor `{}` can
/// stand for "the whole score" (D-030, D-031: a request is bounded; the whole score is its degenerate case).
class AnalysisSpan
{
public:
    static AnalysisSpan wholeScore() { return AnalysisSpan(true, 0, 0); }
    static AnalysisSpan ticks(int startTick, int endTick) { return AnalysisSpan(false, startTick, endTick); }

    bool isWholeScore() const { return m_wholeScore; }
    int startTick() const { return m_startTick; }   ///< meaningful iff !isWholeScore()
    int endTick() const { return m_endTick; }       ///< exclusive; meaningful iff !isWholeScore()

private:
    AnalysisSpan(bool wholeScore, int startTick, int endTick)
        : m_wholeScore(wholeScore), m_startTick(startTick), m_endTick(endTick) {}

    bool m_wholeScore;
    int m_startTick;
    int m_endTick;
};

/// The sub-Piece of the events [eventLo, eventHi) of a prepared `whole` (probe_decoder.sub_piece's
/// construction, the one the bounded-span study measured): those events by index, the notes whose onset
/// falls in them (notesByEvent, which already leaves out the measure-0 notes), every tick, measure number
/// and per-note covariate kept (ap/dp, computed on the whole part, ride along), then prepare(). At the
/// span's edges the prepared facts differ from the whole Piece's as the block comment of
/// tools/batch_analyze.cpp's --span-study lists.
Piece subPieceOfEvents(const Piece& whole, int eventLo, int eventHi);

/// The facts of the score itself, no note read: meter, initial key signature, declared mode, `piece.stem` and
/// `piece.nQuarter`. Lookups only. Not ok for a null score.
AdapterFacts buildScoreFacts(const mu::engraving::Score* score, const std::string& stem);

/// The score's bars in the event facts' numbers (EventRec::measure), by lookups at its two ends.
struct ScoreBars {
    int first = 1;        ///< the first bar that is not a pickup
    int last = 0;
    int startTick = 0;
    int endTick = 0;      ///< the score's end
};
ScoreBars scoreBars(const mu::engraving::Score* score);

/// The tick from which the events are numbered `bar` or higher: the bar's own start, or the next bar's when no
/// measure begins in it. The score's start for a number at or below its first measure's, its end past the last bar.
/// So the events of the bars [m, n] are those in [barStartTick(m), barStartTick(n + 1)). Lookups only.
int barStartTick(const mu::engraving::Score* score, int bar);

/// Build the joint decoder's inputs for one score from the published note-model surface + the score's
/// structural facts. `stem` labels the returned Piece. Never re-walks the note DOM (OI-180).
///
/// `excludeStaves` (OI-204 input-scoping) — staff indices whose notated notes NEVER enter the L1 fact
/// surface the decode reads. This is INPUT selection at the producer/adapter (the layer that owns its
/// input surface, #7), NOT a consumer-side post-filter and NOT an inference change. The notation seams
/// pass their chord-track staves here (the same set the legacy `analyzeHarmonicRhythm` seam excludes),
/// so re-analysis never consumes the imploded chord track's OWN notes (the self-feedback hazard). The
/// EMPTY set (the default; the batch/corpus path) skips nothing -> byte-identical extraction.
AdapterFacts buildAdapterFacts(const mu::engraving::Score* score, const std::string& stem,
                               const std::set<size_t>& excludeStaves = {});

/// The same for a stated span. AnalysisSpan::wholeScore() is the read above. AnalysisSpan::ticks(start, end) gives
///   * the events that overlap the range, none split, with the facts the whole score's read gives them;
///   * the notes that begin in those events, with the facts the whole score's read gives them, and the notes that
///     began before the first event and sound into it, with their real onsets. These reach the decode's reading of
///     what sounds and of what came before, and the fermata context; no event has them among its own notes.
/// A pickup's notes (measure 0), which no factor reads, are left out unless the range is the whole score. The order
/// of two notes of one part with the same onset and pitch is that of the sorts below, which do not promise to keep it.
/// A range without a note gives no event; an empty or inverted range (start >= end) is a failure.
AdapterFacts buildAdapterFacts(const mu::engraving::Score* score, const std::string& stem, const AnalysisSpan& span,
                               const std::set<size_t>& excludeStaves = {});

} // namespace mu::composing::analysis::joint

#endif // MU_COMPOSING_ANALYSIS_JOINT_JOINTFACTADAPTER_H
