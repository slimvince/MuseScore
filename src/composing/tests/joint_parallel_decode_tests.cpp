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

// Joint estimator — OI-387's remedy 5 (fix plan run 7): decodePiece scores segment content in parallel,
// each content score wholly on one thread, so the decode must be BIT-IDENTICAL at every thread count.
// These tests decode real chorales at 1, 2, 3 and 7 threads and at more threads than any boundary has
// content scores (work items), and compare every output value — every DecodeResult field and every field of
// the posterior slice built on it — bit for bit against the 1-thread decode; they check that each content
// score is computed exactly once whatever the thread count (decodeContentScoreCount), that the parallel path
// is taken at 2 threads and more and never at 1 (decodeWorkerBatchCount), and how the thread count is
// resolved (setDecodeThreadCount, MUSE_JOINT_DECODE_THREADS, hardware_concurrency). Read-only over the
// committed tools/joint_estimator/ artifacts. On the code before the remedy this file does not compile (it
// uses only the new interface); there, "worker batches > 0 at 7 threads" is the assertion that would fail.

#include <gtest/gtest.h>

#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <limits>
#include <memory>
#include <optional>
#include <string>
#include <thread>
#include <vector>

#include "composing/analysis/joint/jointadapter.h"
#include "composing/analysis/joint/jointdecoder.h"
#include "composing/analysis/joint/jointweights.h"

#ifndef JOINT_ARTIFACT_DIR
#define JOINT_ARTIFACT_DIR "."
#endif

namespace joint = mu::composing::analysis::joint;

namespace {
// Restores the default thread count when a test ends, whatever it forced.
struct ThreadCountGuard {
    ~ThreadCountGuard() { joint::setDecodeThreadCount(0); }
};

bool sameBits(double a, double b)
{
    std::uint64_t x = 0, y = 0;
    std::memcpy(&x, &a, sizeof x);
    std::memcpy(&y, &b, sizeof y);
    return x == y;
}

void expectDecodesIdentical(const joint::DecodeResult& a, const joint::DecodeResult& b, const std::string& ctx)
{
    EXPECT_EQ(a.stem, b.stem) << ctx;
    EXPECT_EQ(a.complete, b.complete) << ctx;
    EXPECT_EQ(a.nEvents, b.nEvents) << ctx;
    EXPECT_TRUE(sameBits(a.totalScore, b.totalScore)) << ctx << " totalScore " << a.totalScore << " vs "
                                                      << b.totalScore;
    ASSERT_EQ(a.segments.size(), b.segments.size()) << ctx;
    for (size_t s = 0; s < a.segments.size(); ++s) {
        const joint::SegmentSummary& x = a.segments[s];
        const joint::SegmentSummary& y = b.segments[s];
        const std::string where = ctx + " seg " + std::to_string(s);
        EXPECT_EQ(x.i, y.i) << where;
        EXPECT_EQ(x.j, y.j) << where;
        EXPECT_EQ(x.startTick, y.startTick) << where;
        EXPECT_EQ(x.endTick, y.endTick) << where;
        EXPECT_EQ(x.tonicPc, y.tonicPc) << where;
        EXPECT_EQ(x.isMajor, y.isMajor) << where;
        EXPECT_EQ(x.key, y.key) << where;
        EXPECT_EQ(x.classKey, y.classKey) << where;
        EXPECT_EQ(x.rootPc, y.rootPc) << where;
        EXPECT_EQ(x.degree, y.degree) << where;
        EXPECT_EQ(x.quality, y.quality) << where;
        EXPECT_EQ(x.inversion, y.inversion) << where;
        EXPECT_EQ(x.target, y.target) << where;
    }
}

void expectAxesIdentical(const joint::PosteriorAxis& a, const joint::PosteriorAxis& b, const std::string& ctx)
{
    EXPECT_EQ(a.committed, b.committed) << ctx;
    EXPECT_EQ(a.labels, b.labels) << ctx;
    ASSERT_EQ(a.scores.size(), b.scores.size()) << ctx;
    for (size_t k = 0; k < a.scores.size(); ++k) {
        EXPECT_TRUE(sameBits(a.scores[k], b.scores[k])) << ctx << " score " << k;
    }
}

void expectSlicesIdentical(const std::vector<joint::SegmentSlice>& a, const std::vector<joint::SegmentSlice>& b,
                           const std::string& ctx)
{
    ASSERT_EQ(a.size(), b.size()) << ctx;
    for (size_t s = 0; s < a.size(); ++s) {
        expectAxesIdentical(a[s].keyAxis, b[s].keyAxis, ctx + " slice " + std::to_string(s) + " key axis");
        expectAxesIdentical(a[s].chordAxis, b[s].chordAxis, ctx + " slice " + std::to_string(s) + " chord axis");
    }
}

struct Arm {
    std::string name;
    joint::FittedAdapter adapter;
    std::unique_ptr<joint::Vocabulary> vocab;
};

struct ParallelDecodeFixture {
    joint::LoadedCorpus corpus;
    std::vector<Arm> arms;   // the production adapter (embedded, selected weights), and the identity arm
    bool ok = false;
};

ParallelDecodeFixture loadParallelDecodeFixture()
{
    ParallelDecodeFixture f;
    const std::string dir = JOINT_ARTIFACT_DIR;
    f.corpus = joint::loadPiecesFromNoteEvents(dir + "/note_events/note_events.json");
    if (!f.corpus.ok) {
        return f;
    }
    Arm production;
    production.name = "selected";
    production.adapter = joint::FittedAdapter::loadEmbedded(joint::selectedWeights());
    Arm identity;
    identity.name = "identity";
    identity.adapter = joint::FittedAdapter::load(dir, "all");
    if (!production.adapter.loaded() || !identity.adapter.loaded()) {
        return f;
    }
    production.vocab = std::make_unique<joint::Vocabulary>(production.adapter.tables());
    identity.vocab = std::make_unique<joint::Vocabulary>(identity.adapter.tables());
    f.arms.push_back(std::move(production));
    f.arms.push_back(std::move(identity));
    f.ok = true;
    return f;
}

struct CountedDecode {
    joint::DecodeResult result;
    std::uint64_t contentScores = 0;
    std::uint64_t workerBatches = 0;
};

CountedDecode decodeAt(int threads, const joint::Piece& piece, const Arm& arm)
{
    joint::setDecodeThreadCount(threads);
    joint::ChordCache cache;
    const std::uint64_t c0 = joint::decodeContentScoreCount();
    const std::uint64_t b0 = joint::decodeWorkerBatchCount();
    CountedDecode d;
    d.result = joint::decodePiece(piece, arm.adapter, *arm.vocab, cache, /*segCap=*/4, std::optional<int>(0), "");
    d.contentScores = joint::decodeContentScoreCount() - c0;
    d.workerBatches = joint::decodeWorkerBatchCount() - b0;
    return d;
}
} // namespace

TEST(JointParallelDecodeTests, DecodeIsBitIdenticalAtEveryThreadCount)
{
    ThreadCountGuard guard;
    ParallelDecodeFixture f = loadParallelDecodeFixture();
    ASSERT_TRUE(f.ok) << "corpus/adapter load failed";

    for (const Arm& arm : f.arms) {
        // more threads than any boundary's work items: a boundary scores at most segCap (4) segment starts x
        // 7 candidate keys (the top 6 + the signature key) x every vocabulary class.
        const int moreThanWorkItems = static_cast<int>(4 * 7 * arm.vocab->ordered().size()) + 1;
        const std::vector<const char*> stems = (arm.name == "selected")
                                               ? std::vector<const char*> { "bwv324", "bwv352" }
                                               : std::vector<const char*> { "bwv324" };
        for (const char* stem : stems) {
            ASSERT_TRUE(f.corpus.pieces.count(stem)) << stem;
            const joint::Piece& piece = f.corpus.pieces.at(stem);
            const std::string base = arm.name + " " + stem;

            const CountedDecode ref = decodeAt(1, piece, arm);
            ASSERT_TRUE(ref.result.complete) << base;
            ASSERT_GT(ref.result.segments.size(), 1u) << base;
            ASSERT_GT(ref.contentScores, 0u) << base;
            EXPECT_EQ(ref.workerBatches, 0u) << base << ": one thread hands nothing to a worker";

            joint::ChordCache refSliceCache;
            const std::vector<joint::SegmentSlice> refSlices =
                joint::computePosteriorSlice(piece, ref.result.segments, arm.adapter, *arm.vocab, refSliceCache);

            for (int threads : { 2, 3, 7, moreThanWorkItems }) {
                const std::string ctx = base + " threads " + std::to_string(threads);
                const CountedDecode d = decodeAt(threads, piece, arm);
                expectDecodesIdentical(ref.result, d.result, ctx);
                // each content score computed exactly once, whatever the thread count
                EXPECT_EQ(d.contentScores, ref.contentScores) << ctx;
                // the parallel path is taken
                EXPECT_GT(d.workerBatches, 0u) << ctx;

                joint::ChordCache sliceCache;
                const std::vector<joint::SegmentSlice> slices =
                    joint::computePosteriorSlice(piece, d.result.segments, arm.adapter, *arm.vocab, sliceCache);
                expectSlicesIdentical(refSlices, slices, ctx);
            }
        }
    }
}

TEST(JointParallelDecodeTests, SharedChordCacheGivesTheSameDecode)
{
    // The production caller keeps one ChordCache across the decode and the slice; a cache already warm
    // from an earlier decode must not change a parallel decode either.
    ThreadCountGuard guard;
    ParallelDecodeFixture f = loadParallelDecodeFixture();
    ASSERT_TRUE(f.ok) << "corpus/adapter load failed";
    const Arm& arm = f.arms.front();
    const joint::Piece& piece = f.corpus.pieces.at("bwv352");

    const CountedDecode ref = decodeAt(1, piece, arm);
    ASSERT_TRUE(ref.result.complete);

    joint::setDecodeThreadCount(7);
    joint::ChordCache shared;
    const joint::DecodeResult first = joint::decodePiece(piece, arm.adapter, *arm.vocab, shared, 4,
                                                         std::optional<int>(0), "");
    const joint::DecodeResult second = joint::decodePiece(piece, arm.adapter, *arm.vocab, shared, 4,
                                                          std::optional<int>(0), "");
    expectDecodesIdentical(ref.result, first, "cold shared cache");
    expectDecodesIdentical(ref.result, second, "warm shared cache");
}

TEST(JointParallelDecodeTests, ThreadCountResolution)
{
    ThreadCountGuard guard;
    // the default: MUSE_JOINT_DECODE_THREADS if it is an integer >= 1, else hardware_concurrency (1 if unknown)
    joint::setDecodeThreadCount(0);
    const char* env = std::getenv("MUSE_JOINT_DECODE_THREADS");
    long envValue = 0;
    if (env != nullptr && *env != '\0') {
        char* end = nullptr;
        envValue = std::strtol(env, &end, 10);
        if (end == nullptr || *end != '\0') {
            envValue = 0;   // not a plain integer: ignored, as the decoder ignores it
        }
    }
    const unsigned hw = std::thread::hardware_concurrency();
    if (envValue >= 1) {
        EXPECT_EQ(joint::decodeThreadCount(),
                  static_cast<int>(std::min<long>(envValue, std::numeric_limits<int>::max())));
    } else {
        EXPECT_EQ(joint::decodeThreadCount(), hw >= 1 ? static_cast<int>(hw) : 1);
    }
    const int deflt = joint::decodeThreadCount();
    EXPECT_GE(deflt, 1);

    // a forced count wins; 0 or less restores the default
    joint::setDecodeThreadCount(5);
    EXPECT_EQ(joint::decodeThreadCount(), 5);
    joint::setDecodeThreadCount(1);
    EXPECT_EQ(joint::decodeThreadCount(), 1);
    joint::setDecodeThreadCount(-3);
    EXPECT_EQ(joint::decodeThreadCount(), deflt);
    joint::setDecodeThreadCount(0);
    EXPECT_EQ(joint::decodeThreadCount(), deflt);
}
