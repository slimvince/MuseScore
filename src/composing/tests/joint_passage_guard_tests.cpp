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

// The PASSAGE GUARD's cases: what each kind of passage request reads of the score. The bound, the exceptions and how a
// record is judged are in passageguard.h. The status bar's request itself is in notation/tests/
// notationstatusbar_passage_tests.cpp; the product mode of batch_analyze --span-study is guarded by
// tools/test_batch_analyze_span_product.py.
//
// The fixtures: jp_passage.mscx: 20 bars, two staves, bars 15 and 16 in 3/4, a tied chain from bar 8 into bar 10.
// rt_sounding.mscx (record_tones_tests.cpp): an upbeat, which is bar 1 here, and nine bars; a sustain pedal from bar 3 to
// the start of bar 9; a chain from bar 9 into bar 10.

#include <gtest/gtest.h>

#include <filesystem>
#include <fstream>
#include <regex>
#include <set>
#include <string>
#include <vector>

#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/joint/jointnotationproducer.h"
#include "composing/analysis/notemodel/notatedmarks.h"
#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/section/sectionrecordadapter.h"

#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/pedal.h"
#include "engraving/dom/segment.h"

#include "passageguard.h"

namespace joint = mu::composing::analysis::joint;
namespace nm = mu::composing::analysis::notemodel;
using mu::engraving::Fraction;
using mu::engraving::Measure;
using mu::engraving::Segment;
using mu::engraving::SegmentType;
using passageguard::ReadPlace;
using passageguard::SharedRead;
using passageguard::Fixture;
using passageguard::Excepted;
using passageguard::ExceptedReads;
using passageguard::expectInside;
using passageguard::expectSameReads;
using passageguard::readsOutside;
using passageguard::recordOf;

namespace {
constexpr int kBeat = 480;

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
        const joint::NotationRecordResult r
            = joint::produceNotationRecord(f.score, "passage", joint::AnalysisSpan::ticks(p.start, p.end));
        ASSERT_TRUE(r.ok) << p.name << ": " << r.error;
        mu::composing::analysis::AnalyzedSection section;
        const nm::ReadRecord rec = recordOf([&]() {
            section = mu::composing::analysis::analyzeSectionFromRecord(f.score, Fraction::fromTicks(p.start),
                                                                        Fraction::fromTicks(p.end), {}, r.record);
        });
        // the record carries the notes: nothing of the score is read for the regions and their tones
        expectSameReads(rec, nm::ReadRecord(), p.name + ", the section");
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

// A growth of one bar more on each side at a time, up to the limit of 16. The analysis is a stand-in whose reading differs
// at every step, so that only the limit or the score's ends stop the growth; the decoder reads the facts, never the score.
TEST(JointPassageGuardTests, AGrowthToTheLimitReadsEachStepsOwnSpanOnly)
{
    struct Click { const char16_t* file; int bar; int steps; };
    for (const Click& c : { Click { u"data/jp_bars_100.mscx", 50, 17 }, Click { u"data/jp_bars_100.mscx", 3, 17 },
                            Click { u"data/jp_passage.mscx", 12, 12 }, Click { u"data/jp_passage.mscx", 1, 17 },
                            Click { u"data/pb_chorale.mscx", 10, 13 }, Click { u"data/rt_sounding.mscx", 5, 6 } }) {
        const Fixture f(c.file);
        ASSERT_TRUE(f.score);
        const std::string name = f.name + " bar " + std::to_string(c.bar);
        nm::ReadRecorder recorder;
        int steps = 0;
        const joint::BoundedSpanResult r = joint::growBoundedSpan(
            f.score, "click", f.start(c.bar), f.start(c.bar) + kBeat, joint::kPlaceholderBoundedSpanSettings, {},
            [&](const joint::AdapterFacts& facts) {
            joint::NotationRecordResult made;
            joint::RecordSegment segment;
            segment.startTick = facts.piece.events.front().start;
            segment.endTick = facts.piece.events.back().end;
            segment.tonicPc = steps % 2;
            made.record.segments.push_back(segment);
            made.record.slices.emplace_back();
            made.ok = true;
            return made;
        },
            [&](const joint::BoundedSpanStep& s) {
            const int lo = f.barAt(s.fromTick);
            const int hi = f.barAt(s.toTick - 1);
            expectInside(f, recorder.take(), lo, hi, name + ", step " + std::to_string(s.step));
            ++steps;
        });
        ASSERT_TRUE(r.ok) << name << ": " << r.error;
        EXPECT_TRUE(r.ending == joint::BoundedSpanEnding::Limit || r.ending == joint::BoundedSpanEnding::WholeScore) << name;
        EXPECT_EQ(steps, c.steps) << name;
        expectInside(f, recorder.take(), c.bar, c.bar, name + ", the selection's record");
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

// The notated marks of a range: its own measures, the notes for its change points, its lines.
TEST(JointPassageGuardTests, TheMarksOfARangeReadItOnly)
{
    for (const char16_t* file : { u"data/jp_passage.mscx", u"data/nm_marks.mscx", u"data/eb_pedal.mscx",
                                  u"data/rt_sounding.mscx" }) {
        const Fixture f(file);
        ASSERT_TRUE(f.score);
        const int count = static_cast<int>(f.bars.size());
        for (int lo = 1; lo <= count; ++lo) {
            for (int hi : { lo, std::min(lo + 1, count) }) {
                const nm::ReadRecord rec = recordOf([&]() { nm::readNotatedMarks(f.score, f.start(lo), f.start(hi + 1)); });
                const ExceptedReads used = expectInside(f, rec, lo, hi, "marks of " + f.name + " bars " + std::to_string(lo)
                                                        + " to " + std::to_string(hi));
                EXPECT_EQ(used.count(passageguard::kPedalBack), 0u) << "a range of marks is read, not a pedal's notes";
                EXPECT_EQ(static_cast<int>(rec.at(ReadPlace::MarkWalk).ticks.size()), hi - lo + 1);
            }
        }
    }
}

// Every passage of one bar and of two in the scores with pedals; a passage inside a pedal is among them. So too in a score
// with an upbeat and bars split into two measures (jp_irregular).
TEST(JointPassageGuardTests, APassageUnderAPedalReadsBackToItsStartOnly)
{
    int underPedal = 0;
    for (const char16_t* file : { u"data/rt_sounding.mscx", u"data/eb_pedal.mscx", u"data/nm_marks.mscx",
                                  u"data/jp_irregular.mscx" }) {
        const Fixture f(file);
        ASSERT_TRUE(f.score);
        const int count = static_cast<int>(f.bars.size());
        for (int lo = 1; lo <= count; ++lo) {
            for (int hi : { lo, std::min(lo + 1, count) }) {
                const nm::ReadRecord rec = recordOf([&]() {
                    joint::buildAdapterFacts(f.score, "pedal", joint::AnalysisSpan::ticks(f.start(lo), f.start(hi + 1)));
                });
                const ExceptedReads used
                    = expectInside(f, rec, lo, hi, f.name + " bars " + std::to_string(lo) + " to " + std::to_string(hi));
                underPedal += static_cast<int>(used.count(passageguard::kPedalBack));
                EXPECT_EQ(rec.at(ReadPlace::NoteWalk).entries, rec.at(ReadPlace::NoteWalk).largestPass) << "one note model";
            }
        }
    }
    EXPECT_GT(underPedal, 0);
}

// A pedal that starts inside a bar: the notes are read by whole bars, so from that bar's start.
TEST(JointPassageGuardTests, APedalFromInsideABarIsReadFromThatBar)
{
    const Fixture f(u"data/rt_sounding.mscx");
    ASSERT_TRUE(f.score);
    mu::engraving::Spanner* pedal = nullptr;
    for (const auto& entry : f.score->spanner()) {
        pedal = entry.second->isPedal() ? entry.second : pedal;
    }
    ASSERT_TRUE(pedal);
    const Fraction end = pedal->tick2();
    f.score->removeSpanner(pedal);
    pedal->setTick(Fraction::fromTicks(f.start(3) + 2 * kBeat));
    pedal->setTick2(end);
    f.score->addSpanner(pedal);

    const nm::ReadRecord rec = recordOf([&]() {
        joint::buildAdapterFacts(f.score, "pedal", joint::AnalysisSpan::ticks(f.start(6), f.start(7)));
    });
    const ExceptedReads used = expectInside(f, rec, 6, 6, "bar 6");
    ASSERT_EQ(used.count(passageguard::kPedalBack), 1u);
    EXPECT_EQ(used.at(passageguard::kPedalBack).bars, (std::set<int> { 3, 4 }));
}

// Code that walks the score through the shared reads is caught though no place records it, and so is each kind of read.
TEST(JointPassageGuardTests, AWalkNoPlaceRecordsIsCaught)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const auto refused = [&](const std::function<void()>& walk) {
        return readsOutside(f, recordOf(walk), 12, 12).refused.size();
    };
    const int end = f.start(21);
    const auto walkSegments = [&](int fromBar, int endTick) {
        for (const Segment* s = nm::firstSegmentFrom(nm::measureAt(f.score, f.start(fromBar)), SegmentType::ChordRest, endTick);
             s; s = nm::segmentAfter(s, SegmentType::ChordRest, endTick)) {
        }
    };
    EXPECT_EQ(refused([&]() { walkSegments(11, f.start(13) + 1); }), 0u) << "bar 11 to the downbeat of bar 13";
    EXPECT_GT(refused([&]() { walkSegments(12, end); }), 7u);
    EXPECT_EQ(refused([&]() {
        for (const Measure* m = nm::firstMeasureOf(f.score); m; m = nm::measureAfter(m, end)) {
        }
    }), 16u) << "bars 2 to 10 and 14 to 20";
    EXPECT_EQ(refused([&]() { nm::measureBefore(f.bars[10]); }), 1u) << "two bars before";
    EXPECT_EQ(refused([&]() { nm::measureAt(f.score, f.start(5)); }), 1u) << "a lookup elsewhere";
    EXPECT_EQ(refused([&]() { nm::NoteModel::build(f.score, f.start(12), f.start(13) + 481); }), 2u)
        << "one beat past the downbeat: the segment, and the note walk's own entry";
    EXPECT_GT(refused([&]() { nm::NoteModel::build(f.score); }), 7u);
    EXPECT_EQ(refused([&]() {
        const nm::PedalLookBack back(f.start(11));
        nm::measureAt(f.score, f.start(9));
    }), 1u) << "read back for a pedal where none sounds in";
    EXPECT_EQ(refused([&]() { nm::recordRead(SharedRead::LineEnd, f.start(3)); }), 1u) << "no line ends there";
    EXPECT_EQ(refused([&]() { nm::recordRead(SharedRead::MeterChange, f.start(3)); }), 1u) << "no meter changes there";
    EXPECT_EQ(refused([&]() { nm::recordRead(SharedRead::SoundingOnset, f.start(3)); }), 1u) << "no note sounds in from there";
}

// Of the notes after the bound only those of a chain that sounds in it may be read, and no more of them than it has.
TEST(JointPassageGuardTests, MoreNotesAheadThanTheChainsHaveAreRefused)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    ASSERT_EQ(f.chains, (std::vector<std::vector<int> > { { f.start(8), f.start(9), f.start(10) } }));
    const int notes[2] = {};
    const auto refusedOf = [&](int count, int tick, int lo, int hi) {
        const nm::ReadRecord rec = recordOf([&]() {
            for (int i = 0; i < count; ++i) {
                nm::recordRead(SharedRead::TieAhead, tick, &notes[i]);
            }
        });
        return readsOutside(f, rec, lo, hi).refused;
    };
    EXPECT_TRUE(refusedOf(1, f.start(10), 7, 8).empty());
    EXPECT_EQ(refusedOf(2, f.start(10), 7, 8),
              (std::vector<std::string> { "2 notes read ahead, the tied chains account for 1" })) << "another note there";
    EXPECT_EQ(refusedOf(1, f.start(11), 7, 8).size(), 1u) << "past the chain's end";
    EXPECT_EQ(refusedOf(1, f.start(10), 4, 5).size(), 2u) << "a chain that does not sound in the passage";
}

// The exceptions the requests make use of, with how many ticks, notes or lines each reads, whatever the score's length.
TEST(JointPassageGuardTests, TheExceptionsCounted)
{
    using namespace passageguard;
    const auto of = [](const Fixture& f, int lo, int hi) {
        const std::string name = f.name + " bars " + std::to_string(lo) + " to " + std::to_string(hi);
        const nm::ReadRecord rec = recordOf([&]() {
            const joint::NotationRecordResult r = joint::produceNotationRecord(
                f.score, "passage", joint::AnalysisSpan::ticks(f.start(lo), f.start(hi + 1)));
            EXPECT_TRUE(r.ok) << name << ": " << r.error;
        });
        EXPECT_EQ(rec.at(SharedRead::MeterChange).entries, 2 * f.score->sigmap()->size()) << name << ": each read twice";
        EXPECT_LE(rec.at(SharedRead::Lookup).entries, 30u) << name;
        return expectInside(f, rec, lo, hi, name);
    };
    {
        const Fixture f;
        ASSERT_TRUE(f.score);
        const std::pair<const std::string, Excepted> meter { kMeterChange, { { 1, 15, 17 }, 3 } };
        const std::pair<const std::string, Excepted> ends { kScoreEnds, { { 1, 20 }, 2 } };
        EXPECT_EQ(of(f, 12, 12), (ExceptedReads { meter, ends }));
        EXPECT_EQ(of(f, 7, 8), (ExceptedReads { meter, ends, { kTieAhead, { { 10 }, 1 } } }));
        EXPECT_EQ(of(f, 10, 11), (ExceptedReads { meter, ends, { kTieBack, { { 8 }, 1 } } }));
        EXPECT_EQ(of(f, 11, 11), (ExceptedReads { meter, ends, { kTieBack, { { 8, 9 }, 2 } } }));
        EXPECT_EQ(of(f, 1, 20), ExceptedReads());
    }
    {
        const Fixture f(u"data/rt_sounding.mscx");
        ASSERT_TRUE(f.score);
        // the map has an entry after the upbeat too, with the same time signature
        const std::pair<const std::string, Excepted> meter { kMeterChange, { { 1, 2 }, 2 } };
        const std::pair<const std::string, Excepted> ends { kScoreEnds, { { 1, 10 }, 2 } };
        const std::pair<const std::string, Excepted> line { kLineEnd, { { 3, 9 }, 1 } };
        // bar 6 starts under the pedal of bar 3, whose bars 3 and 4 are read back to
        EXPECT_EQ(of(f, 6, 6), (ExceptedReads { meter, ends, line, { kPedalBack, { { 3, 4 }, 5 } },
                                                { kSoundingOnset, { { 3, 4 }, 5 } } }));
        // four whole notes before bar 8 is bar 4, though the pedal starts in bar 3
        const ExceptedReads bar8 = of(f, 8, 8);
        ASSERT_EQ(bar8.count(kPedalBack), 1u);
        EXPECT_EQ(bar8.at(kPedalBack).bars, (std::set<int> { 4, 5, 6 }));
        EXPECT_EQ(of(f, 10, 10).count(kPedalBack), 0u) << "the pedal is over";
    }
}

// The guard sees what goes through the shared score reads. So the files that build a passage's facts, marks, notes and regions
// may not use the engraving code's own ways from a score or a measure to another one. A search of the text: it knows the names below.
TEST(JointPassageGuardTests, TheScoreIsReachedThroughTheSharedReadsOnly)
{
    namespace fs = std::filesystem;
    const fs::path analysis = fs::path(COMPOSING_SRC_DIR) / "analysis";
    std::vector<fs::path> files { analysis / "notemodel/note_model.cpp", analysis / "notemodel/notatedmarks.cpp",
                                  analysis / "section/sectionrecordadapter.cpp" };
    for (const auto& entry : fs::directory_iterator(analysis / "joint")) {
        if (entry.path().extension() == ".cpp" && entry.path().filename() != "jointembeddedartifacts.cpp") {
            files.push_back(entry.path());
        }
    }
    ASSERT_GT(files.size(), 10u);
    const std::regex raw("(\\.|->)(first|last|next|prev|tick2)(Measure|measure|Segment|segment)\\w*\\(|(\\.|->)(next1|prev1)\\w*\\("
                         "|\\b(next|prev)ChordRest\\w*\\(|(\\.|->)(crMeasure|findCR)\\w*\\(|spannerMap\\(\\)(\\.|->)map\\("
                         "|(sc|score|m_score)(\\.|->)(first|last|systems|pages|endTick|measures|spanner)\\(");
    for (const char* walk : { "for (mb = score->first(); mb; mb = mb->next()) {", "for (const System* s : sc->systems()) {",
                              "const Measure* m = m_score->crMeasure(3);", "cr = nextChordRest(cr);",
                              "for (const auto& e : m_score->spannerMap().map()) {", "s = s->next1(SegmentType::ChordRest);" }) {
        EXPECT_TRUE(std::regex_search(std::string(walk), raw)) << walk;
    }
    for (const fs::path& path : files) {
        std::ifstream in(path);
        ASSERT_TRUE(in) << path.string();
        bool shared = false;   // inside note_model.cpp's own section of them
        int sections = 0;
        std::string line;
        for (int number = 1; std::getline(in, line); ++number) {
            if (line.rfind("// ── the shared score reads", 0) == 0) {
                shared = true;
                ++sections;
            } else if (line.rfind("// ── end of the shared score reads", 0) == 0) {
                shared = false;
            }
            const std::string code = line.substr(0, line.find("//"));
            EXPECT_TRUE(shared || !std::regex_search(code, raw)) << path.filename().string() << ":" << number << ": " << line;
        }
        EXPECT_FALSE(shared) << path.string();
        EXPECT_EQ(sections, path.filename() == "note_model.cpp" ? 1 : 0) << path.string();
    }
}
