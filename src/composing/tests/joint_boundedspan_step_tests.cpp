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

// The STEP OF ANY SIZE of the bounded span's growth (fix plan run 11, piece Z; D-035). Pinned here: (a) a step of
// sounding-set changes takes exactly its count of boundaries on each side, where a boundary is an edge of the whole
// score's events; (b) a silence; (c) a step of any whole number of bars; (d) the limit is the same music in both units;
// (e) the checks; (f) what a step reads where a bar is split or silent. The stored setting's own check:
// joint_boundedspan_tests.cpp; what a step reads otherwise: joint_passage_guard_tests.cpp.

#include <gtest/gtest.h>

#include <algorithm>
#include <set>
#include <string>
#include <vector>

#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/notemodel/note_model.h"

#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/tests/utils/scorerw.h"

namespace joint = mu::composing::analysis::joint;
namespace nm = mu::composing::analysis::notemodel;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;
using Ending = joint::BoundedSpanEnding;
using Unit = joint::BoundedSpanStepUnit;

namespace {
joint::BoundedSpanSettings settingsOf(Unit unit, int count, int limitBars)
{
    joint::BoundedSpanSettings s { joint::BoundedSpanStopTest::A, 1, joint::BoundedSpanEmptyStep::E1, limitBars };
    s.requestStep = joint::BoundedSpanStepSize { unit, count };
    return s;
}

struct Loaded {
    MasterScore* score;
    std::set<size_t> excludeStaves;
    joint::Piece whole;
    std::vector<int> boundaries;   // the edges of the whole score's events, ascending

    explicit Loaded(const char16_t* file, const std::set<size_t>& exclude = {})
        : score(ScoreRW::readScore(file)), excludeStaves(exclude)
    {
        whole = joint::buildAdapterFacts(score, "steps", exclude).piece;
        std::set<int> edges;
        for (const joint::EventRec& e : whole.events) {
            edges.insert(e.start);
            edges.insert(e.end);
        }
        boundaries.assign(edges.begin(), edges.end());
    }

    ~Loaded() { delete score; }
    Loaded(const Loaded&) = delete;
    Loaded& operator=(const Loaded&) = delete;

    int end() const { return score->endTick().ticks(); }

    int eventsIn(int from, int to) const
    {
        return static_cast<int>(std::count_if(whole.events.begin(), whole.events.end(), [&](const joint::EventRec& e) {
            return e.start < to && e.end > from;
        }));
    }
};

struct Growth {
    joint::BoundedSpanResult result;
    std::vector<joint::BoundedSpanStep> steps;
};

// A growth whose reading changes at every step, so that only the limit or the score's ends stop it.
Growth growUnsettled(const Loaded& s, int start, int end, const joint::BoundedSpanSettings& settings,
                     const joint::BoundedSpanObserver& also = {})
{
    Growth g;
    const joint::SpanAnalysis changing = [&](const joint::AdapterFacts& facts) {
        joint::NotationRecordResult r;
        joint::RecordSegment segment;
        segment.startTick = facts.piece.events.front().start;
        segment.endTick = facts.piece.events.back().end;
        segment.tonicPc = static_cast<int>(g.steps.size()) % 2;
        r.record.segments.push_back(segment);
        r.record.slices.emplace_back();
        r.ok = true;
        return r;
    };
    g.result = joint::growBoundedSpan(s.score, "steps", start, end, settings, s.excludeStaves, changing,
                                      [&](const joint::BoundedSpanStep& step) {
        g.steps.push_back(step);
        if (also) {
            also(step);
        }
    });
    return g;
}

// The growth of the event `at`, `count` boundaries a step, against the list of boundaries.
void expectBoundarySteps(const Loaded& s, size_t at, int count, int limitBars, const std::string& ctx)
{
    const joint::EventRec& e = s.whole.events[at];
    const Growth g = growUnsettled(s, e.start, e.end, settingsOf(Unit::SoundingSetChanges, count, limitBars));
    ASSERT_TRUE(g.result.ok) << ctx << ": " << g.result.error;

    // the limit's ticks, those of the bars
    const joint::ScoreBars bars = joint::scoreBars(s.score);
    const int limitLo = e.measure - limitBars < bars.first ? 0 : joint::barStartTick(s.score, e.measure - limitBars);
    const int limitHi = joint::barStartTick(s.score, e.measure + limitBars + 1);
    const auto indexOf = [&](int tick) {
        return static_cast<int>(std::lower_bound(s.boundaries.begin(), s.boundaries.end(), tick) - s.boundaries.begin());
    };
    const int first = indexOf(limitLo);
    const int last = indexOf(limitHi + 1) - 1;
    const int lo = indexOf(e.start);
    const int hi = indexOf(e.end);
    ASSERT_EQ(hi, lo + 1) << ctx << ": an event lies between two consecutive boundaries";

    for (const joint::BoundedSpanStep& step : g.steps) {
        const std::string here = ctx + ", step " + std::to_string(step.step);
        const int wantLo = std::max(first, lo - step.step * count);
        const int wantHi = std::min(last, hi + step.step * count);
        // past the last boundary there is only silence: the side may stand at the score's own end
        if (step.fromTick != 0 || wantLo != 0) {
            EXPECT_EQ(step.fromTick, s.boundaries[static_cast<size_t>(wantLo)]) << here;
        }
        if (step.toTick != s.end() || wantHi != static_cast<int>(s.boundaries.size()) - 1) {
            EXPECT_EQ(step.toTick, s.boundaries[static_cast<size_t>(wantHi)]) << here;
        }
        EXPECT_EQ(step.events, s.eventsIn(s.boundaries[static_cast<size_t>(wantLo)],
                                          s.boundaries[static_cast<size_t>(wantHi)])) << here;
    }
    // every step moved on one side at least, and the growth went as far as it may
    for (size_t k = 1; k < g.steps.size(); ++k) {
        EXPECT_TRUE(g.steps[k].fromTick < g.steps[k - 1].fromTick || g.steps[k].toTick > g.steps[k - 1].toTick) << ctx;
    }
    EXPECT_EQ(g.steps.back().events, s.eventsIn(limitLo, limitHi)) << ctx;
    EXPECT_EQ(static_cast<int>(g.result.ending), static_cast<int>(g.steps.back().span.wholeScore() ? Ending::WholeScore
                                                                  : Ending::Limit)) << ctx;
}
} // namespace

// ── (a) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanStepTests, AStepTakesItsCountOfBoundariesOnEachSide)
{
    for (const char16_t* file : { u"data/jp_irregular.mscx", u"data/jp_passage.mscx", u"data/pb_chorale.mscx",
                                  u"data/eb_dense.mscx", u"data/eb_compound.mscx", u"data/nm_tie_chain.mscx",
                                  u"data/nm_two_staff.mscx" }) {
        const Loaded s(file);
        const std::string name = muse::String(file).toStdString();
        ASSERT_FALSE(s.whole.events.empty()) << name;
        const size_t n = s.whole.events.size();
        for (size_t at = 0; at < n; at += std::max<size_t>(1, n / 12)) {
            for (int count : { 1, 2, 5 }) {
                expectBoundarySteps(s, at, count, 8, name + " event " + std::to_string(at) + " by " + std::to_string(count));
            }
        }
    }
    // an excluded staff's notes make no boundary
    const Loaded noBass(u"data/pb_chorale.mscx", { size_t(3) });
    ASSERT_FALSE(noBass.whole.events.empty());
    expectBoundarySteps(noBass, noBass.whole.events.size() / 2, 1, 8, "without the bass");
}

TEST(JointBoundedSpanStepTests, AClickGrowsByOneBeatOnEachSide)
{
    // jp_passage: a quarter-note melody over half notes, so one boundary on each beat
    const Loaded s(u"data/jp_passage.mscx");
    const int beat = 480;
    const int click = joint::barStartTick(s.score, 12) + 2 * beat;
    const Growth g = growUnsettled(s, click, click + beat, settingsOf(Unit::SoundingSetChanges, 1, 8));
    ASSERT_TRUE(g.result.ok) << g.result.error;
    ASSERT_GE(g.steps.size(), 4u);
    for (int k = 0; k < 4; ++k) {
        const joint::BoundedSpanStep& step = g.steps[static_cast<size_t>(k)];
        EXPECT_EQ(step.spanStartTick, click - k * beat) << k;
        EXPECT_EQ(step.spanEndTick, click + (k + 1) * beat) << k;
        EXPECT_EQ(step.events, 2 * k + 1) << k;
    }
    EXPECT_EQ(g.steps[1].span.barLo, 12);
    EXPECT_EQ(g.steps[1].span.barHi, 12) << "beats 2 to 4 of one bar";
    EXPECT_EQ(g.steps[2].span.barHi, 13);
    EXPECT_EQ(g.steps[3].span.barLo, 11);
}

// ── (b) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanStepTests, ASilenceIsCrossedInOneStep)
{
    // jp_irregular: bar 7 is silent
    const Loaded s(u"data/jp_irregular.mscx");
    const int bar7 = joint::barStartTick(s.score, 7);
    const auto after = std::find_if(s.whole.events.begin(), s.whole.events.end(),
                                    [&](const joint::EventRec& e) { return e.start >= bar7; });
    ASSERT_TRUE(after != s.whole.events.begin() && after != s.whole.events.end());
    const joint::EventRec before = *(after - 1);
    ASSERT_LT(before.end, after->start) << "fixture precondition: a silence between the two";
    const Growth g = growUnsettled(s, after->start, after->end, settingsOf(Unit::SoundingSetChanges, 1, 8));
    ASSERT_GE(g.steps.size(), 3u);
    EXPECT_EQ(g.steps[1].fromTick, before.end) << "the silence's other edge";
    EXPECT_EQ(g.steps[1].spanStartTick, after->start) << "no event was added on this side";
    EXPECT_EQ(g.steps[2].fromTick, before.start);
    EXPECT_EQ(g.steps[2].spanStartTick, before.start);
}

// ── (c) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanStepTests, AStepOfAnyWholeNumberOfBars)
{
    const Loaded s(u"data/jp_bars_100.mscx");
    const int bar = 1920;
    struct Want { int count; int limitBars; int lastStep; };
    for (const Want& w : { Want{ 1, 8, 8 }, Want{ 2, 8, 4 }, Want{ 3, 8, 2 }, Want{ 5, 16, 3 }, Want{ 8, 8, 1 },
                           Want{ 9, 8, 0 }, Want{ 2147483647, 32, 0 } }) {
        const std::string ctx = std::to_string(w.count) + " bars, limit " + std::to_string(w.limitBars);
        const Growth g = growUnsettled(s, 50 * bar, 51 * bar, settingsOf(Unit::Bars, w.count, w.limitBars));
        ASSERT_TRUE(g.result.ok) << ctx << ": " << g.result.error;
        EXPECT_EQ(g.result.lastStep, w.lastStep) << ctx;
        EXPECT_EQ(static_cast<int>(g.result.ending), static_cast<int>(Ending::Limit)) << ctx;
        for (const joint::BoundedSpanStep& step : g.steps) {
            EXPECT_EQ(step.spanStartTick, (50 - step.step * w.count) * bar) << ctx;
            EXPECT_EQ(step.spanEndTick, (51 + step.step * w.count) * bar) << ctx;
            EXPECT_EQ(step.span.barLo, 51 - step.step * w.count) << ctx;
            EXPECT_EQ(step.span.barHi, 51 + step.step * w.count) << ctx;
        }
    }
    // the request's step of 1 or 2 bars is the stored setting's
    for (int count : joint::kBoundedSpanStepBars) {
        const Growth asked = growUnsettled(s, 50 * bar, 51 * bar, settingsOf(Unit::Bars, count, 8));
        const Growth stored = growUnsettled(s, 50 * bar, 51 * bar, { joint::BoundedSpanStopTest::A, count,
                                                                     joint::BoundedSpanEmptyStep::E1, 8 });
        ASSERT_EQ(asked.steps.size(), stored.steps.size());
        EXPECT_EQ(asked.steps.back().spanStartTick, stored.steps.back().spanStartTick);
        EXPECT_EQ(asked.steps.back().spanEndTick, stored.steps.back().spanEndTick);
    }
}

// ── (d) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanStepTests, TheLimitIsTheSameMusicInBothUnits)
{
    struct Selection { const char16_t* file; int bar; };
    for (const Selection& sel : { Selection { u"data/jp_bars_100.mscx", 50 }, Selection { u"data/jp_passage.mscx", 10 },
                                  Selection { u"data/jp_passage.mscx", 3 }, Selection { u"data/pb_chorale.mscx", 1 } }) {
        const Loaded s(sel.file);
        const int start = joint::barStartTick(s.score, sel.bar);
        const int end = joint::barStartTick(s.score, sel.bar + 1);
        for (int limitBars : joint::kBoundedSpanLimitBars) {
            const std::string ctx = muse::String(sel.file).toStdString() + " bar " + std::to_string(sel.bar) + " limit "
                                    + std::to_string(limitBars);
            const Growth byBars = growUnsettled(s, start, end, settingsOf(Unit::Bars, 1, limitBars));
            for (int count : { 1, 3 }) {
                const Growth byChanges = growUnsettled(s, start, end, settingsOf(Unit::SoundingSetChanges, count, limitBars));
                ASSERT_TRUE(byBars.result.ok && byChanges.result.ok) << ctx;
                EXPECT_EQ(byChanges.steps.back().spanStartTick, byBars.steps.back().spanStartTick) << ctx;
                EXPECT_EQ(byChanges.steps.back().spanEndTick, byBars.steps.back().spanEndTick) << ctx;
                EXPECT_EQ(static_cast<int>(byChanges.result.ending), static_cast<int>(byBars.result.ending)) << ctx;
                EXPECT_EQ(byChanges.result.cutOff(), byBars.result.cutOff()) << ctx;
            }
        }
    }
}

// ── (e) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanStepTests, TheChecks)
{
    // the default is unchanged: 1 bar, and no step stated by a request
    const joint::BoundedSpanSettings& def = joint::kPlaceholderBoundedSpanSettings;
    EXPECT_FALSE(def.requestStep.has_value());
    EXPECT_EQ(static_cast<int>(def.step().unit), static_cast<int>(Unit::Bars));
    EXPECT_EQ(def.step().count, 1);

    // the stored setting's check does not take the request's sizes
    EXPECT_FALSE(joint::isBoundedSpanStepBars(3));
    EXPECT_TRUE(joint::isBoundedSpanSettings(settingsOf(Unit::Bars, 3, 8)));
    EXPECT_TRUE(joint::isBoundedSpanSettings(settingsOf(Unit::SoundingSetChanges, 7, 32)));
    const Loaded s(u"data/jp_bars_5.mscx");
    for (const joint::BoundedSpanSettings& bad : { settingsOf(Unit::Bars, 0, 8), settingsOf(Unit::SoundingSetChanges, 0, 8),
                                                   settingsOf(Unit::SoundingSetChanges, -1, 8),
                                                   settingsOf(static_cast<Unit>(7), 1, 8),
                                                   settingsOf(Unit::SoundingSetChanges, 1, 9) }) {
        EXPECT_FALSE(joint::isBoundedSpanSettings(bad));
        const Growth g = growUnsettled(s, 0, 1920, bad);
        EXPECT_FALSE(g.result.ok);
        EXPECT_FALSE(g.result.error.empty());
        EXPECT_TRUE(g.steps.empty());
    }
}

// ── (f) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanStepTests, AStepReadsItsOwnMeasuresAndOneOnEachSide)
{
    // jp_irregular: a pickup, a bar split into two measures, two meters, a silent bar and a silent last bar
    const Loaded s(u"data/jp_irregular.mscx");
    const auto measureAt = [&](int tick) { return s.score->tick2measure(mu::engraving::Fraction::fromTicks(tick)); };
    for (const joint::EventRec& e : s.whole.events) {
        nm::ReadRecorder recorder;
        growUnsettled(s, e.start, e.end, settingsOf(Unit::SoundingSetChanges, 1, 8), [&](const joint::BoundedSpanStep& step) {
            const mu::engraving::Measure* first = measureAt(step.fromTick);
            const mu::engraving::Measure* last = measureAt(step.toTick - 1);
            first = first->prevMeasure() ? first->prevMeasure() : first;
            last = last->nextMeasure() ? last->nextMeasure() : last;
            const nm::ReadRecord record = recorder.take();
            for (int i = 0; i < static_cast<int>(nm::ReadPlace::Count); ++i) {
                const nm::ReadPlace place = static_cast<nm::ReadPlace>(i);
                if (place == nm::ReadPlace::PointLookup || place == nm::ReadPlace::TiedChain) {
                    continue;
                }
                for (int tick : record.at(place).ticks) {
                    EXPECT_TRUE(first->tick().ticks() <= tick && tick < last->endTick().ticks())
                        << "event at " << e.start << ", step " << step.step << " (" << step.fromTick << " to " << step.toTick
                        << "): place '" << nm::readPlaceName(place) << "' touched " << tick;
                }
            }
        });
    }
}
