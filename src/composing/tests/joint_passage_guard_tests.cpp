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

// The PASSAGE GUARD (fix plan run 11, piece P; D-030, D-031): an analysis request for a passage reads that passage,
// not the score. A notemodel::ReadRecorder names, place by place, the measures each request touched and how many
// entries it read or made. ALLOWED for a span: its measures, the one before and the one after; the measures of a tied
// chain sounding into them (ReadPlace::TiedChain, reached by the ties, never by a walk); and single lookups
// (ReadPlace::PointLookup), whose number may not grow with the score. For a growth the span is each step's
// own. The product mode of batch_analyze --span-study is guarded the same way by
// tools/test_batch_analyze_span_product.py.
//
// The fixture jp_passage.mscx: 20 bars, two staves, bars 15 and 16 in 3/4, a tied chain from bar 8 into bar 10.

#include <gtest/gtest.h>

#include <algorithm>
#include <functional>
#include <set>
#include <string>
#include <vector>

#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/joint/jointnotationproducer.h"
#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/section/sectionrecordadapter.h"

#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/segment.h"
#include "engraving/tests/utils/scorerw.h"

namespace joint = mu::composing::analysis::joint;
namespace nm = mu::composing::analysis::notemodel;
using mu::engraving::Fraction;
using mu::engraving::MasterScore;
using mu::engraving::Measure;
using mu::engraving::ScoreRW;
using mu::engraving::Segment;
using mu::engraving::SegmentType;
using nm::ReadPlace;

namespace {
constexpr int kBeat = 480;

struct Fixture {
    MasterScore* score = ScoreRW::readScore(u"data/jp_passage.mscx");
    std::vector<const Measure*> bars;

    Fixture()
    {
        for (const Measure* m = score ? score->firstMeasure() : nullptr; m; m = m->nextMeasure()) {
            bars.push_back(m);
        }
    }

    ~Fixture() { delete score; }
    Fixture(const Fixture&) = delete;
    Fixture& operator=(const Fixture&) = delete;

    /// The start tick of bar `number`, counted from 1; one past the last bar gives the score's end.
    int start(int number) const
    {
        return number > static_cast<int>(bars.size()) ? score->endTick().ticks()
               : bars[static_cast<size_t>(number - 1)]->tick().ticks();
    }

    /// The bar number a touched tick lies in.
    int barAt(int tick) const
    {
        int n = 1;
        while (n < static_cast<int>(bars.size()) && start(n + 1) <= tick) {
            ++n;
        }
        return n;
    }

    std::set<int> barsOf(const std::set<int>& ticks) const
    {
        std::set<int> out;
        for (int t : ticks) {
            out.insert(barAt(t));
        }
        return out;
    }
};

std::string listed(const std::set<int>& numbers)
{
    std::string s;
    for (int n : numbers) {
        s += (s.empty() ? "" : " ") + std::to_string(n);
    }
    return s;
}

// The places at which a passage request may touch only its measures, with the entries one measure can hold there.
struct GuardedPlace {
    ReadPlace place;
    int perBar;
};

// jp_passage has at most 4 segments, 4 events and 6 notes that begin in a bar. An event search may read an event
// twice, the decoder gets events and notes, and the grid is asked once per note and up to 4 times per bar.
const std::vector<GuardedPlace>& guardedPlaces()
{
    static const std::vector<GuardedPlace> places {
        { ReadPlace::NoteWalk, 4 }, { ReadPlace::FactNotes, 6 }, { ReadPlace::MeterWalk, 1 },
        { ReadPlace::GridFill, 10 }, { ReadPlace::BarMap, 1 }, { ReadPlace::MeterFields, 1 },
        { ReadPlace::EventLattice, 4 }, { ReadPlace::SpanCut, 8 }, { ReadPlace::DecoderInput, 10 },
        { ReadPlace::BarList, 4 }, { ReadPlace::BarRange, 4 }, { ReadPlace::GrowthSelection, 8 },
        { ReadPlace::ModalReading, 6 },
    };
    return places;
}

// Every place of `rec` stays inside the bars [lo - 1, hi + 1] of a span over the bars [lo, hi].
void expectInside(const Fixture& f, const nm::ReadRecord& rec, int lo, int hi, const std::string& ctx)
{
    const int first = std::max(1, lo - 1);
    const int last = std::min(static_cast<int>(f.bars.size()), hi + 1);
    for (const GuardedPlace& g : guardedPlaces()) {
        const nm::ReadRecord::Place& p = rec.at(g.place);
        std::set<int> outside;
        for (int bar : f.barsOf(p.ticks)) {
            if (bar < first || bar > last) {
                outside.insert(bar);
            }
        }
        EXPECT_TRUE(outside.empty()) << ctx << ": place '" << nm::readPlaceName(g.place) << "' touched bar(s) "
                                     << listed(outside) << " outside " << first << " to " << last;
        const int bound = g.perBar * (last - first + 1);
        EXPECT_LE(static_cast<int>(p.largestPass), bound)
            << ctx << ": place '" << nm::readPlaceName(g.place) << "' read or made " << p.largestPass
            << " entries in one pass";
    }
    // the ties may be followed out of the read bars only along the one chain, bars 8 to 10, and only when it sounds
    // in them
    const bool chainSounds = first <= 10 && last >= 8;
    for (int bar : f.barsOf(rec.at(ReadPlace::TiedChain).ticks)) {
        EXPECT_TRUE(chainSounds && 8 <= bar && bar <= 10) << ctx << ": a tie was followed to bar " << bar;
    }
}

nm::ReadRecord recordOf(const std::function<void()>& request)
{
    nm::ReadRecorder recorder;
    request();
    return recorder.take();
}

// The same reads at every place, single lookups included.
void expectSameReads(const nm::ReadRecord& a, const nm::ReadRecord& b, const std::string& ctx)
{
    for (int i = 0; i < static_cast<int>(ReadPlace::Count); ++i) {
        const ReadPlace place = static_cast<ReadPlace>(i);
        EXPECT_EQ(a.at(place).ticks, b.at(place).ticks) << ctx << ": " << nm::readPlaceName(place);
        EXPECT_EQ(a.at(place).entries, b.at(place).entries) << ctx << ": " << nm::readPlaceName(place);
    }
}

struct Passage {
    std::string name;
    int start;
    int end;
    int barLo;
    int barHi;
};

std::vector<Passage> passages(const Fixture& f)
{
    const int end = f.start(21);
    return {
        { "two bars in the middle, a tied chain sounding in", f.start(10), f.start(12), 10, 11 },
        { "starting and ending inside a bar", f.start(11) + kBeat, f.start(12) + 2 * kBeat, 11, 12 },
        { "at the start", 0, f.start(3), 1, 2 },
        { "at the end", f.start(19), end, 19, 20 },
        { "a click on one note", f.start(12) + 2 * kBeat, f.start(12) + 3 * kBeat, 12, 12 },
        { "over the change of meter", f.start(15), f.start(16), 15, 15 },
    };
}
} // namespace

TEST(JointPassageGuardTests, TheFixture)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    ASSERT_EQ(f.bars.size(), 20u);
    EXPECT_EQ(f.start(16) - f.start(15), 3 * kBeat);
    EXPECT_EQ(f.start(18) - f.start(17), 4 * kBeat);
    const nm::NoteModel model = nm::NoteModel::build(f.score);
    int chained = 0;
    for (const nm::NoteEvent& e : model.notes()) {
        chained += (e.onset == f.start(8) && e.release == f.start(11)) ? 1 : 0;
    }
    EXPECT_EQ(chained, 1) << "a note tied from bar 8 to the end of bar 10";
}

TEST(JointPassageGuardTests, ATickRangeReadsItsPassageOnly)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    for (const Passage& p : passages(f)) {
        const nm::ReadRecord rec = recordOf([&]() {
            const joint::NotationRecordResult r
                = joint::produceNotationRecord(f.score, "passage", joint::AnalysisSpan::ticks(p.start, p.end));
            EXPECT_TRUE(r.ok) << p.name << ": " << r.error;
        });
        expectInside(f, rec, p.barLo, p.barHi, p.name);
        EXPECT_GT(rec.at(ReadPlace::NoteWalk).entries, 0u) << p.name;
        EXPECT_EQ(rec.at(ReadPlace::NoteWalk).entries, rec.at(ReadPlace::NoteWalk).largestPass)
            << p.name << ": one request builds one note model";
        // the passage itself was read
        const std::set<int> decoded = f.barsOf(rec.at(ReadPlace::DecoderInput).ticks);
        for (int bar = p.barLo; bar <= p.barHi; ++bar) {
            EXPECT_EQ(decoded.count(bar), 1u) << p.name << ": bar " << bar << " did not reach the decoder";
        }
    }
}

// The section MuseScore's commands show, built from a passage's record: its regions' tones included.
TEST(JointPassageGuardTests, ASectionOfAPassageReadsItsPassageOnly)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    int withRegions = 0;
    for (const Passage& p : passages(f)) {
        joint::NotationRecordResult r;
        const nm::ReadRecord request = recordOf([&]() {
            r = joint::produceNotationRecord(f.score, "passage", joint::AnalysisSpan::ticks(p.start, p.end));
        });
        ASSERT_TRUE(r.ok) << p.name << ": " << r.error;
        mu::composing::analysis::AnalyzedSection section;
        const nm::ReadRecord rec = recordOf([&]() {
            section = mu::composing::analysis::analyzeSectionFromRecord(f.score, Fraction::fromTicks(p.start),
                                                                        Fraction::fromTicks(p.end), {}, r.record);
        });
        expectInside(f, rec, p.barLo, p.barHi, p.name + ", the section");
        EXPECT_LE(rec.at(ReadPlace::PointLookup).entries, request.at(ReadPlace::PointLookup).entries) << p.name;
        EXPECT_EQ(section.regions.size(), r.record.segments.size()) << p.name;
        withRegions += section.regions.empty() ? 0 : 1;
        for (const mu::composing::analysis::AnalyzedRegion& region : section.regions) {
            EXPECT_FALSE(region.tones.empty()) << p.name << ": the region at tick " << region.startTick;
        }
    }
    EXPECT_GE(withRegions, 5) << "only the click has no region: nothing is struck in it";
}

TEST(JointPassageGuardTests, EveryStepOfAGrowthReadsItsOwnSpanOnly)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    for (const Passage& p : passages(f)) {
        nm::ReadRecorder recorder;
        int steps = 0;
        int lastLo = p.barLo;
        int lastHi = p.barHi;
        const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(
            f.score, "passage", p.start, p.end,
            { joint::BoundedSpanStopTest::B, 1, joint::BoundedSpanEmptyStep::E1, 8 }, {},
            [&](const joint::BoundedSpanStep& s) {
            lastLo = f.barAt(s.spanStartTick);
            lastHi = f.barAt(s.spanEndTick - 1);
            EXPECT_EQ(lastLo, std::max(1, p.barLo - s.step)) << p.name;
            EXPECT_EQ(lastHi, std::min(20, p.barHi + s.step)) << p.name;
            expectInside(f, recorder.take(), lastLo, lastHi, p.name + ", step " + std::to_string(s.step));
            ++steps;
        });
        ASSERT_TRUE(r.ok) << p.name << ": " << r.error;
        EXPECT_GE(steps, 3) << p.name << ": the stop test needs three equal steps";
        // what is read after the last step: the selection's modal reading
        expectInside(f, recorder.take(), p.barLo, p.barHi, p.name + ", the selection's record");
    }
}

TEST(JointPassageGuardTests, EveryStepOfAGrowthByBoundariesReadsItsOwnSpanOnly)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    for (const Passage& p : passages(f)) {
        for (int count : { 1, 3 }) {
            joint::BoundedSpanSettings settings { joint::BoundedSpanStopTest::B, 1, joint::BoundedSpanEmptyStep::E1, 8 };
            settings.requestStep = joint::BoundedSpanStepSize { joint::BoundedSpanStepUnit::SoundingSetChanges, count };
            nm::ReadRecorder recorder;
            int steps = 0;
            int insideOneBar = 0;
            int lastLo = p.barLo;
            int lastHi = p.barHi;
            const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(
                f.score, "passage", p.start, p.end, settings, {}, [&](const joint::BoundedSpanStep& s) {
                lastLo = f.barAt(s.fromTick);
                lastHi = f.barAt(s.toTick - 1);
                insideOneBar += (s.step > 0 && lastLo == lastHi) ? 1 : 0;
                // the search for the step's own ticks included
                expectInside(f, recorder.take(), lastLo, lastHi,
                             p.name + " by " + std::to_string(count) + ", step " + std::to_string(s.step));
                ++steps;
            });
            ASSERT_TRUE(r.ok) << p.name << ": " << r.error;
            EXPECT_GE(steps, 3) << p.name;
            if (p.name == "a click on one note" && count == 1) {
                EXPECT_GE(insideOneBar, 1) << "a step that stays inside the bar";
            }
            expectInside(f, recorder.take(), lastLo, lastHi, p.name + ", the selection's record");
        }
    }
}

TEST(JointPassageGuardTests, TheNoteModelReadsItsLoadedSpanOnly)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    nm::ReadRecorder recorder;
    nm::NoteModel model = nm::NoteModel::build(f.score, f.start(11), f.start(12));
    expectInside(f, recorder.take(), 11, 11, "build");
    model.extend(nm::NoteModel::Direction::Later, 4 * kBeat);
    expectInside(f, recorder.take(), 11, 12, "extend later");
    model.extend(nm::NoteModel::Direction::Earlier, 4 * kBeat);
    expectInside(f, recorder.take(), 10, 12, "extend earlier");
}

TEST(JointPassageGuardTests, AChainSoundingInIsReachedByItsTies)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    nm::ReadRecorder recorder;
    const nm::NoteModel model = nm::NoteModel::build(f.score, f.start(10), f.start(11));
    int held = 0;
    for (const nm::NoteEvent& e : model.notes()) {
        held += e.onset == f.start(8) ? 1 : 0;
    }
    EXPECT_EQ(held, 1);
    EXPECT_EQ(f.barsOf(recorder.record().at(ReadPlace::NoteWalk).ticks), std::set<int>{ 10 });
    EXPECT_EQ(f.barsOf(recorder.record().at(ReadPlace::TiedChain).ticks), (std::set<int>{ 8, 9 }));
}

TEST(JointPassageGuardTests, NothingOfTheWholeScoreIsKeptBetweenRequests)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const Passage p = passages(f).front();
    const auto passage = [&]() {
        joint::produceNotationRecord(f.score, "passage", joint::AnalysisSpan::ticks(p.start, p.end));
    };
    const nm::ReadRecord before = recordOf(passage);
    joint::produceNotationRecord(f.score, "passage", joint::AnalysisSpan::wholeScore());
    expectSameReads(recordOf(passage), before, "after a whole-score request");
    // single lookups: a few per read bar and per change of meter, never one per bar of the score
    EXPECT_LE(before.at(ReadPlace::PointLookup).entries, 60u);
}

// Whether the opening prior applies (D-450) is asked of the first measure and the one the passage starts in, by lookups.
TEST(JointPassageGuardTests, WhetherAPassageStartsInTheFirstMeasureIsAPointTest)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    struct Case { std::string name; int start; int end; int barLo; int barHi; bool first; };
    for (const Case& c : { Case{ "from inside bar 1", kBeat, f.start(3), 1, 2, true },
                           Case{ "from bar 2, next to the first", f.start(2), f.start(4), 2, 3, false },
                           Case{ "from bar 12", f.start(12), f.start(14), 12, 13, false } }) {
        const nm::ReadRecord rec = recordOf([&]() {
            const joint::AdapterFacts fx
                = joint::buildAdapterFacts(f.score, "passage", joint::AnalysisSpan::ticks(c.start, c.end));
            EXPECT_EQ(fx.startsInFirstMeasure, c.first) << c.name;
        });
        expectInside(f, rec, c.barLo, c.barHi, c.name);
        // the lookups: the first measure, the changes of meter (bars 1, 15 and 17), the passage and its neighbors
        for (int bar : f.barsOf(rec.at(ReadPlace::PointLookup).ticks)) {
            EXPECT_TRUE(bar == 1 || bar == 15 || bar == 17 || (c.barLo - 1 <= bar && bar <= c.barHi + 1))
                << c.name << ": a lookup in bar " << bar;
        }
    }
}

TEST(JointPassageGuardTests, AWholeScoreRequestReadsEveryBar)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const nm::ReadRecord rec = recordOf([&]() {
        EXPECT_TRUE(joint::produceNotationRecord(f.score, "passage", joint::AnalysisSpan::wholeScore()).ok);
    });
    for (ReadPlace place : { ReadPlace::NoteWalk, ReadPlace::FactNotes, ReadPlace::GridFill, ReadPlace::BarMap,
                             ReadPlace::EventLattice, ReadPlace::DecoderInput }) {
        EXPECT_EQ(f.barsOf(rec.at(place).ticks).size(), f.bars.size()) << nm::readPlaceName(place);
    }
}
