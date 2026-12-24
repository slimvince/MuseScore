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

// THE OPENING PRIOR BELONGS TO THE SCORE'S OPENING (D-450; fix plan run 11, piece O): what the opening key signature
// and declared mode say conditions the key the score begins in. A passage that starts in the score's first measure is
// read with it, a passage that starts later is not: there the opening signature may say anything, the reading stays.
//
// The fixtures' music stands still while the opening signature and mode of staff 0, the ones the facts read, are set to
// the signatures of 6 and 3 flats, none, 3 and 6 sharps, in major and in minor.

#include <gtest/gtest.h>

#include <algorithm>
#include <memory>
#include <optional>
#include <set>
#include <string>
#include <tuple>
#include <vector>

#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/joint/jointnotationproducer.h"

#include "engraving/dom/key.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/staff.h"
#include "engraving/tests/utils/scorerw.h"

namespace joint = mu::composing::analysis::joint;
using mu::engraving::Fraction;
using mu::engraving::Key;
using mu::engraving::KeyMode;
using mu::engraving::KeySigEvent;
using mu::engraving::MasterScore;
using mu::engraving::Measure;
using mu::engraving::ScoreRW;

namespace {
constexpr int kBeat = 480;

// What was read: each segment's ticks, key and chord.
using Reading = std::vector<std::tuple<int, int, std::string, std::string> >;

Reading readingOf(const std::vector<joint::RecordSegment>& segments)
{
    Reading out;
    for (const joint::RecordSegment& s : segments) {
        out.emplace_back(s.startTick, s.endTick, s.key, s.classKey);
    }
    return out;
}

// The start tick of the measure `index` measures after the first.
int measureStart(const MasterScore* score, int index)
{
    const Measure* m = score->firstMeasure();
    for (int i = 0; i < index; ++i) {
        m = m->nextMeasure();
    }
    return m->tick().ticks();
}

void setOpening(MasterScore* score, int fifths, KeyMode mode)
{
    KeySigEvent opening;
    opening.setConcertKey(Key(fifths));
    opening.setMode(mode);
    score->staff(0)->setKey(Fraction(0, 1), opening);
}

// The readings of [start, end) under every opening.
std::set<Reading> readingsUnderEveryOpening(MasterScore* score, int start, int end)
{
    std::set<Reading> out;
    for (int fifths : { -6, -3, 0, 3, 6 }) {
        for (KeyMode mode : { KeyMode::MAJOR, KeyMode::MINOR }) {
            setOpening(score, fifths, mode);
            const joint::NotationRecordResult r
                = joint::produceNotationRecord(score, "opening", joint::AnalysisSpan::ticks(start, end));
            EXPECT_TRUE(r.ok) << r.error;
            EXPECT_EQ(r.record.sigFifths, std::optional<int>(fifths));   // the opening was read
            EXPECT_FALSE(r.record.segments.empty());
            out.insert(readingOf(r.record.segments));
        }
    }
    return out;
}
} // namespace

TEST(JointOpeningPriorTests, APassageFromLaterInTheScoreIsReadWithoutTheOpeningSignature)
{
    // jp_passage opens in C major; from bar 5 its signature and its music are G major's
    const std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"data/jp_passage.mscx"));
    ASSERT_TRUE(score);
    const auto bar = [&](int number) { return measureStart(score.get(), number - 1); };
    EXPECT_EQ(readingsUnderEveryOpening(score.get(), bar(6), bar(8)).size(), 1u) << "bars 6 and 7";
    EXPECT_EQ(readingsUnderEveryOpening(score.get(), bar(6) + kBeat, bar(8)).size(), 1u) << "from inside bar 6";
    EXPECT_EQ(readingsUnderEveryOpening(score.get(), bar(2), bar(4)).size(), 1u) << "from the second measure";
    EXPECT_EQ(readingsUnderEveryOpening(score.get(), bar(19), bar(20) + 4 * kBeat).size(), 1u) << "at the end";
}

TEST(JointOpeningPriorTests, APassageFromTheFirstMeasureIsReadWithIt)
{
    const std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"data/jp_passage.mscx"));
    ASSERT_TRUE(score);
    const int end = measureStart(score.get(), 2);
    EXPECT_GT(readingsUnderEveryOpening(score.get(), 0, end).size(), 1u);
    EXPECT_GT(readingsUnderEveryOpening(score.get(), kBeat, end).size(), 1u) << "from inside the first measure";
}

TEST(JointOpeningPriorTests, APickupIsTheFirstMeasure)
{
    const std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"data/jp_irregular.mscx"));
    ASSERT_TRUE(score);
    const int bar1 = measureStart(score.get(), 1);
    ASSERT_EQ(bar1, kBeat) << "the fixture opens with a pickup of one quarter note";
    EXPECT_GT(readingsUnderEveryOpening(score.get(), 0, bar1 + 4 * kBeat).size(), 1u) << "from the pickup";
    EXPECT_EQ(readingsUnderEveryOpening(score.get(), bar1, bar1 + 4 * kBeat).size(), 1u) << "from bar 1";
}

TEST(JointOpeningPriorTests, AGrowthReadsTheOpeningOnceItReachesIt)
{
    // from bar 1, which a pickup precedes: step 0 starts after the first measure, step 1 in it
    const std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"data/jp_irregular.mscx"));
    ASSERT_TRUE(score);
    std::vector<std::set<Reading> > steps;
    for (int fifths : { -6, 0, 6 }) {
        for (KeyMode mode : { KeyMode::MAJOR, KeyMode::MINOR }) {
            setOpening(score.get(), fifths, mode);
            const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(
                score.get(), "opening", measureStart(score.get(), 1), measureStart(score.get(), 2),
                { joint::BoundedSpanStopTest::A, 1, joint::BoundedSpanEmptyStep::E1, 8 }, {},
                [&](const joint::BoundedSpanStep& s) {
                steps.resize(std::max(steps.size(), static_cast<size_t>(s.step) + 1));
                steps[static_cast<size_t>(s.step)].insert(readingOf(s.reading));
            });
            ASSERT_TRUE(r.ok) << r.error;
        }
    }
    ASSERT_GE(steps.size(), 2u);
    EXPECT_EQ(steps[0].size(), 1u);
    EXPECT_GT(steps[1].size(), 1u);
}
