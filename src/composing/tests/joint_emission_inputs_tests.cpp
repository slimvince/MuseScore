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

// Joint estimator — OI-387's remedy 4 (fix plan run 7): each note's inputs to the within-segment emission
// terms are computed ONCE per decode, not once per (segment, state). Count tests over the adapter's
// query counters (joint::emissionLogpCallCount / spellingLogpCallCount): during one decodePiece (and one
// computePosteriorSlice) the pitch-emission query runs once per distinct (metric class, approach,
// departure, tied) combination and category, and the spelling query once per distinct (lof relative to
// the key, mode) pair — independent of the segment cap and of how many candidate states are scored.
// On the code before the remedy both counts grew with every (segment, state) evaluation, so these
// equalities failed there. The results themselves are unchanged bit for bit: that is proved by the
// existing decode parity (joint_decoder_tests), the slice-vs-segmentContentScore bit-exact tests
// (joint_slice_tests), the snapshot goldens and the batch baseline.
// Read-only over the committed tools/joint_estimator/ artifacts.

#include <gtest/gtest.h>

#include <array>
#include <cstdint>
#include <memory>
#include <optional>
#include <set>
#include <string>
#include <utility>
#include <vector>

#include "composing/analysis/joint/jointadapter.h"
#include "composing/analysis/joint/jointdecoder.h"

#ifndef JOINT_ARTIFACT_DIR
#define JOINT_ARTIFACT_DIR "."
#endif

namespace joint = mu::composing::analysis::joint;

namespace {
// gen_label_tables._PC_TO_FIFTHS — an independent test oracle (not the code-under-test's pcToFifths).
const int kEmissionTestPcToFifths[12] = { 0, -5, 2, -3, 4, -1, 6, 1, -4, 3, -2, 5 };

struct EmissionInputsFixture {
    joint::LoadedCorpus corpus;
    joint::FittedAdapter adapter;     // identity arm (the counts do not depend on the weights)
    std::unique_ptr<joint::Vocabulary> vocab;
    bool ok = false;
};

EmissionInputsFixture loadEmissionInputsFixture()
{
    EmissionInputsFixture f;
    const std::string dir = JOINT_ARTIFACT_DIR;
    f.corpus = joint::loadPiecesFromNoteEvents(dir + "/note_events/note_events.json");
    if (!f.corpus.ok) {
        return f;
    }
    f.adapter = joint::FittedAdapter::load(dir, "all");
    if (!f.adapter.loaded()) {
        return f;
    }
    f.vocab = std::make_unique<joint::Vocabulary>(f.adapter.tables());
    f.ok = true;
    return f;
}

// The expected query counts for one whole-piece table: 3 x the distinct emission covariate
// combinations of the scored notes (the notes notesByEvent holds), and the distinct (lof - key fifths,
// mode) pairs over those notes and the 24 keys.
struct ExpectedQueries {
    std::uint64_t emission = 0;
    std::uint64_t spelling = 0;
    std::uint64_t scoredNotes = 0;
};

ExpectedQueries expectedQueries(const joint::Piece& piece)
{
    std::set<std::array<int, 4> > ctx;
    std::set<std::pair<int, bool> > spell;
    ExpectedQueries q;
    for (const std::vector<int>& evNotes : piece.notesByEvent) {
        for (int idx : evNotes) {
            const joint::NoteRec& n = piece.notes[idx];
            ++q.scoredNotes;
            const std::array<int, 4> c = { n.mc, n.ap, n.dp, n.tied != 0 ? 1 : 0 };
            ctx.insert(c);
            for (int t = 0; t < 12; ++t) {
                spell.insert(std::make_pair(n.lof - kEmissionTestPcToFifths[t], true));
                spell.insert(std::make_pair(n.lof - kEmissionTestPcToFifths[t], false));
            }
        }
    }
    q.emission = 3 * static_cast<std::uint64_t>(ctx.size());
    q.spelling = static_cast<std::uint64_t>(spell.size());
    return q;
}
} // namespace

TEST(JointEmissionInputsTests, DecodeQueriesEachNoteInputOncePerDecode)
{
    EmissionInputsFixture f = loadEmissionInputsFixture();
    ASSERT_TRUE(f.ok) << "corpus/adapter load failed";

    for (const char* stem : { "bwv324", "bwv352" }) {
        ASSERT_TRUE(f.corpus.pieces.count(stem)) << stem;
        const joint::Piece& piece = f.corpus.pieces.at(stem);
        const ExpectedQueries q = expectedQueries(piece);
        ASSERT_GT(q.scoredNotes, 0u) << stem;

        for (int segCap : { 1, 4 }) {
            joint::ChordCache cache;
            const std::uint64_t e0 = joint::emissionLogpCallCount();
            const std::uint64_t s0 = joint::spellingLogpCallCount();
            const joint::DecodeResult r = joint::decodePiece(piece, f.adapter, *f.vocab, cache, segCap,
                                                             std::optional<int>(0), "");
            const std::uint64_t emissionQueries = joint::emissionLogpCallCount() - e0;
            const std::uint64_t spellingQueries = joint::spellingLogpCallCount() - s0;
            if (segCap == 4) {
                ASSERT_TRUE(r.complete) << stem;   // (at seg_cap 1 a one-onset event may leave no candidate)
            }
            // once per decode: the counts are those of one table, whatever the segment cap.
            EXPECT_EQ(emissionQueries, q.emission) << stem << " segCap " << segCap;
            EXPECT_EQ(spellingQueries, q.spelling) << stem << " segCap " << segCap;
            // and bounded by the covariate space (4 metric classes x 3 x 3 x 2 combinations x 3 categories),
            // not by the number of notes x states the decode scores.
            EXPECT_LE(emissionQueries, 3u * 72u) << stem << " segCap " << segCap;
        }
    }
}

TEST(JointEmissionInputsTests, PosteriorSliceQueriesEachNoteInputOncePerCall)
{
    EmissionInputsFixture f = loadEmissionInputsFixture();
    ASSERT_TRUE(f.ok) << "corpus/adapter load failed";
    const joint::Piece& piece = f.corpus.pieces.at("bwv324");
    const ExpectedQueries q = expectedQueries(piece);

    joint::ChordCache cache;
    const joint::DecodeResult r = joint::decodePiece(piece, f.adapter, *f.vocab, cache, 4,
                                                     std::optional<int>(0), "");
    ASSERT_TRUE(r.complete);
    ASSERT_GT(r.segments.size(), 1u);

    const std::uint64_t e0 = joint::emissionLogpCallCount();
    const std::uint64_t s0 = joint::spellingLogpCallCount();
    const std::vector<joint::SegmentSlice> slice =
        joint::computePosteriorSlice(piece, r.segments, f.adapter, *f.vocab, cache);
    ASSERT_EQ(slice.size(), r.segments.size());
    // the slice re-scores every segment under 24 keys and every class; its inputs are tabled once.
    EXPECT_EQ(joint::emissionLogpCallCount() - e0, q.emission);
    EXPECT_EQ(joint::spellingLogpCallCount() - s0, q.spelling);
}
