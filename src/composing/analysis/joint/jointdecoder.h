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

#ifndef MU_COMPOSING_ANALYSIS_JOINT_JOINTDECODER_H
#define MU_COMPOSING_ANALYSIS_JOINT_JOINTDECODER_H

#include <array>
#include <cstdint>
#include <map>
#include <optional>
#include <string>
#include <unordered_map>
#include <vector>

#include "jointadapter.h"
#include "jointprimitives.h"
#include "jointtables.h"

// The joint estimator's DECODER — the C++ port of the exact block-factorized semi-Markov Viterbi in
// probe_decoder.decode_piece, plus the candidate generation, the chord vocabulary, the within-segment
// factor scoring, and the cadence factor. Byte-for-byte parity with the Python probe is the goal
// (probe_corpus_decode.json is the oracle). The decode is a deterministic function of the note-event
// facts, the loaded tables/marginal, and the weight vector; ties are broken by the SAME
// dict-insertion order the Python uses, which this port reproduces with insertion-ordered containers.
// DORMANT (no production consumer). Spec: cowork_joint_estimator_factorization.md §5.

namespace mu::composing::analysis::joint {
// The module's pinned tick convention: ticks per quarter note of every tick a Piece carries (the
// note_events.json provenance field ticks_per_quarter; music21_batch.py's round(offset * 480); the
// fact adapter reads the engraving's ticks, whose DIVISION is the same 480). The decoder's four-beat
// cadence approach window and the batch render's region duration in quarters are stated in it.
inline constexpr int kJointTicksPerQuarter = 480;

// A note record (note_events.json note fields; `beat` is not used by the decode arithmetic).
struct NoteRec {
    int onset = 0, dur = 0, pc = 0, midi = 0, lof = 0, part = 0, measure = 0, mc = 0, ap = 0, dp = 0,
        tied = 0, ferm = 0;
    double beat = 0.0;
};

// An event record (note_events.json event fields).
struct EventRec {
    int start = 0, end = 0, measure = 0, mc = 0, ferm = 0;
    double beat = 0.0;
};

// A prepared piece: the event lattice + notes + the derived per-event facts the decoder reads.
struct Piece {
    std::string stem;
    std::vector<EventRec> events;
    std::vector<NoteRec> notes;
    int nQuarter = 0;

    // populated by prepare()
    std::vector<std::vector<int> > notesByEvent;    // note indices whose ONSET is in event e (non-anacrusis)
    std::vector<std::optional<int> > evBass;         // per event: lowest-midi note's pc, or none
    std::vector<PcMask> evOnsetPcs;                  // per event: onset pcs
    std::vector<char> evFermCtx;                     // per event: gfb fermata-context flag
    std::vector<std::array<int, 3> > liveNotes;       // (onset, offset, pc) for non-anacrusis notes, by onset

    void prepare();
    PcMask overlapPcs(int i, int j) const;           // pcs sounding in [start_i, end_{j-1})
    PcMask approachWindowPcs(int i) const;           // pcs sounding in the 4 beats before event i (★R1)
};

// Per-(tonic,mode,class) chord content: member pcs, ordered factors, and the (possibly chromatic) root.
struct ChordInfo {
    std::optional<PcMask> mem;
    std::optional<std::vector<ChordFactor> > fac;
    std::optional<int> root;
};

class ChordCache
{
public:
    const ChordInfo& get(const LabelClass& cls, int tonic, bool isMajor);
private:
    std::unordered_map<std::string, ChordInfo> m_cache;
};

/// The gradeable root of a chromatic class (AugSixth/Neapolitan) that chordFactorPcs leaves rootless,
/// or -1 for none (probe_decoder.chromatic_root_pc).
int chromaticRootPc(const LabelClass& cls, int tonic, bool isMajor);

// The chord-class vocabulary (inversion-free classes) — probe_decoder.Vocabulary, in Python insertion
// order (first appearance over the sorted table keys, then the chromatic completions).
class Vocabulary
{
public:
    explicit Vocabulary(const JointTables& tables);
    const std::vector<std::pair<std::string, LabelClass> >& ordered() const { return m_ordered; }
    const LabelClass* find(const std::string& ckey) const;
private:
    std::vector<std::pair<std::string, LabelClass> > m_ordered;
    std::unordered_map<std::string, size_t> m_index;
};

// One decoded segment, published as the grade-ready summary the probe artifact stores.
struct SegmentSummary {
    int i = 0, j = 0, startTick = 0, endTick = 0, tonicPc = 0;
    bool isMajor = true;
    std::string key, classKey;
    std::optional<int> rootPc;
    std::string degree, quality, inversion, target;
};

struct DecodeResult {
    std::string stem;
    std::vector<SegmentSummary> segments;
    double totalScore = 0.0;
    int nEvents = 0;
    bool complete = false;
};

// ── The posterior slice (notation output-surface contract §3.3 GROUP (i); the established
// content-score uncertainty surface). Additive: computed POST-decode by re-scoring the committed
// span under alternative readings; the decode itself is unchanged. GROUP (ii) forward-backward
// marginals are OI-193's later step and are NOT produced here. ──────────────────────────────────

// One axis of a segment's slice: a FULL candidate list (no truncation) as parallel arrays — `labels`
// and `scores` in lock-step, `committed` the index of the committed reading. The KEY axis holds the
// committed chord class re-scored under every scoreable candidate key (KEYS_24 order: tonic 0..11,
// major before minor); the CHORD axis holds every scoreable vocabulary class re-scored under the
// committed key (vocabulary class-key SORTED order). A candidate is "scoreable" iff its root is
// defined AND its within-segment content score is finite (mirrors probe_decoder._segment_posterior).
struct PosteriorAxis {
    std::vector<std::string> labels;   // key strings (key axis) or class keys (chord axis)
    std::vector<double> scores;        // weighted within-segment content score, lock-step with labels
    int committed = -1;                // index of the committed reading in labels/scores
};
struct SegmentSlice {
    PosteriorAxis keyAxis;
    PosteriorAxis chordAxis;
};

/// The per-segment posterior slice (contract §3.3 group (i)) for a decode's committed segments — the
/// C++ mirror of probe_decoder's key-axis/chord-axis re-scoring, built on segmentContentScore's own
/// scoring path (so it inherits the established Neumaier bit-parity; every published score equals
/// segmentContentScore of that candidate bit for bit). One SegmentSlice per input segment, same order.
/// Each note's emission inputs are tabled once per call (OI-387's remedy 4).
std::vector<SegmentSlice> computePosteriorSlice(const Piece& piece,
                                                const std::vector<SegmentSummary>& segments,
                                                const FittedAdapter& adapter, const Vocabulary& vocab,
                                                ChordCache& cache);

/// Diagnostic: the weighted within-segment content score of one candidate — the value the Viterbi
/// scores as that candidate's content (score_segment_content). Used to localize decode-parity divergences.
/// Tables the emission inputs of the span's notes per call (the Viterbi and the slice table them once per
/// call).
double segmentContentScore(const Piece& piece, int i, int j, int tonic, bool isMajor,
                           const LabelClass& cls, const FittedAdapter& adapter, ChordCache& cache);

/// The number of threads decodePiece scores segment content on (OI-387's remedy 5): the value given to
/// setDecodeThreadCount if it is >= 1; else the environment variable MUSE_JOINT_DECODE_THREADS if it is an
/// integer >= 1 (read once at start-up — batch_analyze and the test executables honor it); else
/// std::thread::hardware_concurrency() (1 if unknown). No decode result depends on it.
int decodeThreadCount();
/// Force decodePiece's thread count for this process (tests); 0 (or less) restores the default above.
void setDecodeThreadCount(int threads);
/// Test-visible counts in this process, monotonic and never reset, with no effect on a result: how many
/// content scores decodePiece has computed, and how many of its batches of content scores it handed to
/// worker threads (0 when every batch ran on the calling thread).
std::uint64_t decodeContentScoreCount();
std::uint64_t decodeWorkerBatchCount();

/// The exact semi-Markov Viterbi. `segCap` = the segment-length cap in events; `sigFifths` /
/// `declaredMode` are the initial-state prior inputs. Uses the full 24-key set with the ratified
/// top-K key prune (K=6, as committed). Each note's emission inputs (pitch emission per category,
/// spelling per key, boundary per event) are tabled once per decode (OI-387's remedy 4), each entry the
/// same adapter call the scoring made, so the decode is bit-identical to rescoring them per state. The
/// content scores of the segments ending at each boundary are computed in parallel on
/// decodeThreadCount() threads, each score wholly on one thread (OI-387's remedy 5), so the decode is
/// bit-identical at every thread count; the transition pass stays sequential.
DecodeResult decodePiece(const Piece& piece, const FittedAdapter& adapter, const Vocabulary& vocab,
                         ChordCache& cache, int segCap, std::optional<int> sigFifths,
                         const std::string& declaredMode);

// The committed note_events.json, parsed into prepared pieces.
struct LoadedCorpus {
    bool ok = false;
    std::string error;
    int ticksPerQuarter = 0;   // the artifact's recorded value; the decode assumes kJointTicksPerQuarter
                               // and nothing compares the two at load yet (H-7.1-11)
    std::map<std::string, Piece> pieces;
};
LoadedCorpus loadPiecesFromNoteEvents(const std::string& noteEventsPath);
} // namespace mu::composing::analysis::joint

#endif // MU_COMPOSING_ANALYSIS_JOINT_JOINTDECODER_H
