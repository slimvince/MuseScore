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

// Joint estimator — the BOUNDED SPAN: a selection's growth and its four settings (fix plan run 10, piece B2;
// D-035, D-260 to D-264). Pinned here: (a) how every growth ends, and on which step it answers, for each stop
// test, step, empty-step rule and limit, on made-up sequences of analyses; (b) the widening, a pickup included;
// (c) on a score: every step is the fresh analysis of its span, the record covers the selection only, and every
// step is one span request; (d) the edge duties; (e) the four settings: their defaults and alternatives.

#include <gtest/gtest.h>

#include <cstdint>
#include <set>
#include <string>
#include <vector>

#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/composingconfiguration.h"

#include "engraving/dom/masterscore.h"
#include "engraving/tests/utils/scorerw.h"
#include "settings.h"

namespace joint = mu::composing::analysis::joint;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;
using Ending = joint::BoundedSpanEnding;
using Stop = joint::BoundedSpanStopTest;
using Empty = joint::BoundedSpanEmptyStep;

namespace {
constexpr int kBar = 1920;

// A score of `bars` bars (100, 5 or 1) of one whole note each.
struct BarsScore {
    MasterScore* score;

    explicit BarsScore(int bars)
        : score(ScoreRW::readScore(u"data/jp_bars_" + muse::String::number(bars) + u".mscx")) {}
    ~BarsScore() { delete score; }
    BarsScore(const BarsScore&) = delete;
    BarsScore& operator=(const BarsScore&) = delete;
};

// Facts of a score of `bars` bars (numbered from `firstBar`), one event in each and no note.
joint::AdapterFacts madeUpFacts(int bars, int firstBar = 1)
{
    joint::AdapterFacts fx;
    fx.ok = true;
    fx.piece.stem = "made-up";
    for (int i = 0; i < bars; ++i) {
        joint::EventRec e;
        e.start = i * kBar;
        e.end = (i + 1) * kBar;
        e.measure = firstBar + i;
        fx.piece.events.push_back(e);
    }
    return fx;
}

// The analysis of a step as one segment over its whole span.
joint::RecordSegment wholeSpanSegment(const joint::AdapterFacts& facts)
{
    joint::RecordSegment s;
    s.startTick = facts.piece.events.front().start;
    s.endTick = facts.piece.events.back().end;
    return s;
}

// The growth of the selection of bar `selected` (from 0), whose step k gives the reading script[k]: '.' is an empty
// analysis, any other character one segment over the whole span with that character as its class.
joint::BoundedSpanResult growScripted(const BarsScore& bars, int selected, const std::string& script,
                                      const joint::BoundedSpanSettings& settings)
{
    size_t k = 0;
    const joint::SpanAnalysis analyze = [&](const joint::AdapterFacts& facts) {
        joint::NotationRecordResult r;
        if (k >= script.size()) {
            r.error = "the growth went past the script";
            return r;
        }
        const char c = script[k++];
        if (c != '.') {
            joint::RecordSegment s = wholeSpanSegment(facts);
            s.classKey = std::string(1, c);
            r.record.segments.push_back(s);
            r.record.slices.emplace_back();
        }
        r.ok = true;
        return r;
    };
    return joint::growBoundedSpan(bars.score, "scripted", selected * kBar, (selected + 1) * kBar, settings, {}, analyze);
}

struct Case {
    std::string script;
    joint::BoundedSpanSettings settings;
    Ending ending;
    int lastStep;
    int answerStep;   // -1: no answer
    bool cutOff;
    bool held;
};

void expectCases(const BarsScore& bars, int selected, const std::vector<Case>& cases)
{
    ASSERT_TRUE(bars.score);
    for (const Case& c : cases) {
        const std::string ctx = "'" + c.script + "' stop test " + (c.settings.stopTest == Stop::A ? "A" : "B") + " step "
                                + std::to_string(c.settings.stepBars) + " E"
                                + std::to_string(static_cast<int>(c.settings.emptyStep) + 1) + " limit "
                                + std::to_string(c.settings.limitBars);
        const joint::BoundedSpanResult r = growScripted(bars, selected, c.script, c.settings);
        ASSERT_TRUE(r.ok) << ctx << ": " << r.error;
        EXPECT_EQ(static_cast<int>(r.ending), static_cast<int>(c.ending)) << ctx;
        EXPECT_EQ(r.lastStep, c.lastStep) << ctx;
        EXPECT_EQ(r.answerStep, c.answerStep) << ctx;
        EXPECT_EQ(r.answered, c.answerStep >= 0) << ctx;
        EXPECT_EQ(r.cutOff(), c.cutOff) << ctx;
        EXPECT_EQ(r.stopTestHeld, c.held) << ctx;
        if (c.answerStep < 0) {
            EXPECT_TRUE(r.record.segments.empty()) << ctx;
            continue;
        }
        // the answering step's reading, cut to the selection
        ASSERT_EQ(r.record.segments.size(), 1u) << ctx;
        EXPECT_EQ(r.record.segments[0].classKey, std::string(1, c.script[static_cast<size_t>(c.answerStep)])) << ctx;
        EXPECT_EQ(r.record.segments[0].startTick, selected * kBar) << ctx;
        EXPECT_EQ(r.record.segments[0].endTick, (selected + 1) * kBar) << ctx;
        EXPECT_EQ(r.record.slices.size(), 1u) << ctx;
    }
}

void expectSameSegments(const std::vector<joint::RecordSegment>& x, const std::vector<joint::RecordSegment>& y,
                        const std::string& ctx)
{
    ASSERT_EQ(x.size(), y.size()) << ctx;
    for (size_t i = 0; i < x.size(); ++i) {
        EXPECT_EQ(x[i].startTick, y[i].startTick) << ctx;
        EXPECT_EQ(x[i].endTick, y[i].endTick) << ctx;
        EXPECT_EQ(x[i].key, y[i].key) << ctx;
        EXPECT_EQ(x[i].classKey, y[i].classKey) << ctx;
        EXPECT_EQ(x[i].chordSymbol, y[i].chordSymbol) << ctx;
        EXPECT_EQ(x[i].romanNumeral, y[i].romanNumeral) << ctx;
    }
}
} // namespace

// ── (a) the ends of a growth ─────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanTests, StopTestsAndEmptySteps)
{
    const BarsScore bars(100);
    expectCases(bars, 50, {
        // the stop tests
        { "AA", { Stop::A, 1, Empty::E1, 32 }, Ending::Settled, 1, 1, false, true },
        { "ABB", { Stop::A, 1, Empty::E1, 32 }, Ending::Settled, 2, 2, false, true },
        { "AAA", { Stop::B, 1, Empty::E1, 32 }, Ending::Settled, 2, 2, false, true },
        { "AABBB", { Stop::B, 2, Empty::E1, 32 }, Ending::Settled, 4, 4, false, true },
        // an empty step between equal readings: E1 counts again, E2 skips it, E3 ends there
        { "A.AA", { Stop::A, 1, Empty::E1, 32 }, Ending::Settled, 3, 3, false, true },
        { "A.A", { Stop::A, 1, Empty::E2, 32 }, Ending::Settled, 2, 2, false, true },
        { "A.", { Stop::A, 1, Empty::E3, 32 }, Ending::EmptyStep, 1, 0, true, false },
        { "AA.AAA", { Stop::B, 1, Empty::E1, 32 }, Ending::Settled, 5, 5, false, true },
        { "AA.A", { Stop::B, 1, Empty::E2, 32 }, Ending::Settled, 3, 3, false, true },
        { "AA.", { Stop::B, 1, Empty::E3, 32 }, Ending::EmptyStep, 2, 1, true, false },
        // E2 compares with the last non-empty reading, not with the first
        { "A..BB", { Stop::A, 1, Empty::E2, 32 }, Ending::Settled, 4, 4, false, true },
        // empty steps before the first non-empty one end nothing under any rule
        { "..AA", { Stop::A, 1, Empty::E1, 32 }, Ending::Settled, 3, 3, false, true },
        { "..AA", { Stop::A, 1, Empty::E2, 32 }, Ending::Settled, 3, 3, false, true },
        { "..AA", { Stop::A, 1, Empty::E3, 32 }, Ending::Settled, 3, 3, false, true },
        { "..AB.", { Stop::A, 1, Empty::E3, 32 }, Ending::EmptyStep, 4, 3, true, false },
    });
}

TEST(JointBoundedSpanTests, TheLimit)
{
    const BarsScore bars(100);
    const std::string changing = "ABABABABABABABABABABABABABABABABAB";   // 34 steps
    const std::string emptied = "A" + std::string(33, '.');
    const std::string nothing(34, '.');
    expectCases(bars, 50, {
        { changing, { Stop::A, 1, Empty::E1, 8 }, Ending::Limit, 8, 8, true, false },
        { changing, { Stop::A, 1, Empty::E1, 16 }, Ending::Limit, 16, 16, true, false },
        { changing, { Stop::A, 1, Empty::E1, 32 }, Ending::Limit, 32, 32, true, false },
        { changing, { Stop::A, 2, Empty::E1, 8 }, Ending::Limit, 4, 4, true, false },
        { changing, { Stop::B, 2, Empty::E1, 32 }, Ending::Limit, 16, 16, true, false },
        // the last non-empty reading at or before the limit
        { emptied, { Stop::A, 1, Empty::E1, 8 }, Ending::Limit, 8, 0, true, false },
        { emptied, { Stop::A, 1, Empty::E2, 16 }, Ending::Limit, 16, 0, true, false },
        // no reading at all: no answer, and still marked
        { nothing, { Stop::A, 1, Empty::E1, 8 }, Ending::Limit, 8, -1, true, false },
        { nothing, { Stop::A, 1, Empty::E3, 8 }, Ending::Limit, 8, -1, true, false },
        // the stop test at the limit's own step still counts
        { "ABABABABB", { Stop::A, 1, Empty::E1, 8 }, Ending::Settled, 8, 8, false, true },
        { "ABABABAAB", { Stop::B, 1, Empty::E1, 8 }, Ending::Limit, 8, 8, true, false },
    });
}

TEST(JointBoundedSpanTests, BothEndsOfTheScore)
{
    const BarsScore bars(5);
    // the middle bar reaches both ends at step 2; the first bar only at step 4, since growth goes on on one side
    expectCases(bars, 2, {
        { "ABA", { Stop::A, 1, Empty::E1, 32 }, Ending::WholeScore, 2, 2, false, false },
        { "ABB", { Stop::A, 1, Empty::E1, 32 }, Ending::WholeScore, 2, 2, false, true },
        { "AB", { Stop::A, 2, Empty::E1, 32 }, Ending::WholeScore, 1, 1, false, false },
        { "AB.", { Stop::A, 1, Empty::E1, 32 }, Ending::WholeScore, 2, 1, false, false },
        { "AB.", { Stop::A, 1, Empty::E3, 32 }, Ending::EmptyStep, 2, 1, true, false },
        { "...", { Stop::A, 1, Empty::E1, 32 }, Ending::WholeScore, 2, -1, false, false },
    });
    expectCases(bars, 0, { { "ABABA", { Stop::A, 1, Empty::E1, 32 }, Ending::WholeScore, 4, 4, false, false } });
    expectCases(BarsScore(1), 0, { { "A", { Stop::A, 1, Empty::E1, 32 }, Ending::WholeScore, 0, 0, false, false } });
}

// ── (b) the widening ─────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanTests, WideningTakesThePickupOncePastTheFirstBar)
{
    const joint::AdapterFacts fx = madeUpFacts(7, 0);   // bars 0 (a pickup) to 6, event i in bar i
    const joint::EventBars bars = joint::eventBars(fx.piece);
    EXPECT_EQ(bars.first, 1);
    EXPECT_EQ(bars.last, 6);
    EXPECT_TRUE(bars.monotone);
    EXPECT_EQ(bars.rows.size(), 7u);

    const joint::GrowthSelection sel { 3, 3, 3, 4 };
    struct Want { int stepBars; int step; int eventLo; int eventHi; int barLo; int barHi; bool whole; };
    for (const Want& w : { Want{ 1, 0, 3, 4, 3, 3, false }, Want{ 1, 1, 2, 5, 2, 4, false },
                           Want{ 1, 2, 1, 6, 1, 5, false }, Want{ 1, 3, 0, 7, 1, 6, true },
                           Want{ 2, 1, 1, 6, 1, 5, false }, Want{ 2, 2, 0, 7, 1, 6, true } }) {
        const joint::GrowthSpan g = joint::growthSpan(fx.piece, bars, sel, w.stepBars, w.step);
        const std::string ctx = "step " + std::to_string(w.step) + " of " + std::to_string(w.stepBars) + " bars";
        EXPECT_EQ(g.eventLo, w.eventLo) << ctx;
        EXPECT_EQ(g.eventHi, w.eventHi) << ctx;
        EXPECT_EQ(g.barLo, w.barLo) << ctx;
        EXPECT_EQ(g.barHi, w.barHi) << ctx;
        EXPECT_EQ(g.wholeScore(), w.whole) << ctx;
    }
}

// ── (c) on a score ───────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanTests, EveryStepIsAFreshSpanRequestAndTheRecordCoversTheSelectionOnly)
{
    MasterScore* score = ScoreRW::readScore(u"data/pb_chorale.mscx");
    ASSERT_TRUE(score);
    const joint::AdapterFacts fx = joint::buildAdapterFacts(score, "pb_chorale");
    ASSERT_TRUE(fx.ok) << fx.error;
    int lo = 0;
    int hi = 0;
    ASSERT_TRUE(joint::eventRangeOfBars(fx.piece, 4, 4, lo, hi));
    const int start = fx.piece.events[static_cast<size_t>(lo)].start;
    const int end = fx.piece.events[static_cast<size_t>(hi - 1)].end;

    const std::uint64_t whole0 = joint::notationRecordProduceCount();
    const std::uint64_t span0 = joint::notationRecordSpanProduceCount();
    std::vector<joint::BoundedSpanStep> steps;
    const joint::BoundedSpanResult res = joint::produceBoundedNotationRecord(
        score, "pb_chorale", start, end, { Stop::A, 1, Empty::E1, 32 }, {},
        [&](const joint::BoundedSpanStep& s) { steps.push_back(s); });
    ASSERT_TRUE(res.ok) << res.error;
    ASSERT_GE(res.lastStep, 1) << "a settled reading needs two steps";
    EXPECT_EQ(steps.size(), static_cast<size_t>(res.lastStep) + 1);
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 0u);
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, steps.size());

    // D-264: each step is what a fresh request for its span gives
    for (const joint::BoundedSpanStep& s : steps) {
        const std::string ctx = "step " + std::to_string(s.step);
        const joint::NotationRecordResult fresh = joint::produceNotationRecord(
            score, "pb_chorale", joint::AnalysisSpan::ticks(s.spanStartTick, s.spanEndTick));
        ASSERT_TRUE(fresh.ok) << ctx << ": " << fresh.error;
        EXPECT_EQ(static_cast<int>(fresh.record.segments.size()), s.segments) << ctx;
        expectSameSegments(s.reading, joint::readingInside(fresh.record, start, end), ctx);
        if (s.step != res.answerStep) {
            continue;
        }
        // D-260: the answer is that record cut to the selection
        expectSameSegments(res.record.segments, s.reading, ctx);
        ASSERT_EQ(res.record.slices.size(), res.record.segments.size()) << ctx;
        const std::vector<int> kept = joint::spanViewSegments(fresh.record, start, end);
        for (size_t i = 0; i < kept.size(); ++i) {
            EXPECT_EQ(res.record.slices[i].keyAxis.scores,
                      fresh.record.slices[static_cast<size_t>(kept[i])].keyAxis.scores) << ctx;
        }
    }
    EXPECT_EQ(res.record.spanStartTick, start);
    EXPECT_EQ(res.record.spanEndTick, end);
    ASSERT_FALSE(res.record.segments.empty());
    EXPECT_EQ(res.record.segments.front().startTick, start);
    EXPECT_EQ(res.record.segments.back().endTick, end);

    // the modal reading counts the notes that begin in the selection, each once
    int counted = 0;
    for (const joint::ModalKeyRun& run : res.record.modalReading) {
        for (const joint::ModalDegree& d : run.degrees) {
            for (const joint::ModalInflection& i : d.inflections) {
                counted += i.onsetCount;
            }
        }
    }
    int onsets = 0;
    for (const joint::NoteRec& n : fx.piece.notes) {
        onsets += (n.measure != 0 && start <= n.onset && n.onset < end) ? 1 : 0;
    }
    EXPECT_GT(onsets, 0);
    EXPECT_EQ(counted, onsets);
    delete score;
}

TEST(JointBoundedSpanTests, ASelectionInsideAnEventIsNotOverstepped)
{
    const BarsScore bars(100);
    ASSERT_TRUE(bars.score);
    const joint::SpanAnalysis analyze = [](const joint::AdapterFacts& facts) {
        joint::NotationRecordResult r;
        r.record.segments.push_back(wholeSpanSegment(facts));
        r.record.slices.emplace_back();
        r.ok = true;
        return r;
    };
    const joint::BoundedSpanResult r = joint::growBoundedSpan(bars.score, "inside", 5 * kBar + 480, 6 * kBar + 960,
                                                              { Stop::A, 1, Empty::E1, 8 }, {}, analyze);
    ASSERT_TRUE(r.ok) << r.error;
    EXPECT_EQ(r.record.spanStartTick, 5 * kBar + 480);
    EXPECT_EQ(r.record.spanEndTick, 6 * kBar + 960);
    ASSERT_EQ(r.record.segments.size(), 1u);
    EXPECT_EQ(r.record.segments[0].startTick, 5 * kBar + 480);
    EXPECT_EQ(r.record.segments[0].endTick, 6 * kBar + 960);
}

// ── (d) the edge duties ──────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanTests, EdgeDuties)
{
    const joint::BoundedSpanSettings ok { Stop::A, 1, Empty::E1, 32 };
    MasterScore* sc = ScoreRW::readScore(u"data/nm_slice_rest.mscx");
    ASSERT_TRUE(sc) << "failed to read nm_slice_rest.mscx";
    const joint::AdapterFacts fx = joint::buildAdapterFacts(sc, "rest");
    ASSERT_TRUE(fx.ok) << fx.error;
    ASSERT_EQ(fx.piece.events.size(), 2u);   // fixture precondition: rests between the two events
    const std::uint64_t whole0 = joint::notationRecordProduceCount();
    const std::uint64_t span0 = joint::notationRecordSpanProduceCount();

    const joint::BoundedSpanResult rests = joint::produceBoundedNotationRecord(
        sc, "rest", fx.piece.events[0].end, fx.piece.events[1].start, ok);
    EXPECT_TRUE(rests.ok) << rests.error;
    EXPECT_FALSE(rests.answered);
    EXPECT_FALSE(rests.cutOff());
    EXPECT_EQ(static_cast<int>(rests.ending), static_cast<int>(Ending::NoEvents));
    EXPECT_TRUE(rests.record.segments.empty());

    EXPECT_FALSE(joint::produceBoundedNotationRecord(sc, "rest", 480, 480, ok).ok);
    EXPECT_FALSE(joint::produceBoundedNotationRecord(sc, "rest", 480, 0, ok).ok);
    EXPECT_FALSE(joint::produceBoundedNotationRecord(nullptr, "none", 0, 480, ok).ok);
    for (const joint::BoundedSpanSettings& bad : { joint::BoundedSpanSettings{ Stop::A, 0, Empty::E1, 32 },
                                                   joint::BoundedSpanSettings{ Stop::A, 3, Empty::E1, 32 },
                                                   joint::BoundedSpanSettings{ Stop::A, 1, Empty::E1, 0 },
                                                   joint::BoundedSpanSettings{ static_cast<Stop>(7), 1, Empty::E1, 32 },
                                                   joint::BoundedSpanSettings{ Stop::A, 1, static_cast<Empty>(7), 32 } }) {
        const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(sc, "rest", 0, 480, bad);
        EXPECT_FALSE(r.ok);
        EXPECT_FALSE(r.error.empty());
        EXPECT_TRUE(r.record.segments.empty());
    }
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, 0u) << "none of these analyzes anything";
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 0u);
    delete sc;

    // a step that fails fails the growth: no partial result (the script ends before the reading settles)
    const BarsScore bars(100);
    ASSERT_TRUE(bars.score);
    const joint::BoundedSpanResult failed = growScripted(bars, 50, "AB", ok);
    EXPECT_FALSE(failed.ok);
    EXPECT_FALSE(failed.answered);
    EXPECT_TRUE(failed.record.segments.empty());
    EXPECT_EQ(failed.error, "the growth went past the script");
}

// ── (e) the settings ─────────────────────────────────────────────────────────────────────────────────
TEST(JointBoundedSpanTests, SettingsDefaultsAndAlternatives)
{
    mu::composing::ComposingConfiguration cfg;
    cfg.init();
    const joint::BoundedSpanSettings& def = joint::kPlaceholderBoundedSpanSettings;
    EXPECT_TRUE(joint::isBoundedSpanSettings(def));

    // a transaction that is rolled back: nothing is written to the settings file
    muse::settings()->beginTransaction(false);
    muse::settings()->setLocalValue(muse::Settings::Key("composing", "composing/boundedSpanStepBars"), muse::Val(2));
    EXPECT_EQ(cfg.boundedSpanStepBars(), 2);
    cfg.setBoundedSpanStepBars(1);
    EXPECT_EQ(cfg.boundedSpanStepBars(), 1);
    cfg.setBoundedSpanStepBars(3);   // not an alternative: refused
    EXPECT_EQ(cfg.boundedSpanStepBars(), 1);
    for (int bars : joint::kBoundedSpanLimitBars) {
        cfg.setBoundedSpanLimitBars(bars);
        EXPECT_EQ(cfg.boundedSpanLimitBars(), bars);
    }
    cfg.setBoundedSpanLimitBars(64);
    EXPECT_EQ(cfg.boundedSpanLimitBars(), 32);
    for (Stop s : { Stop::B, Stop::A }) {
        cfg.setBoundedSpanStopTest(s);
        EXPECT_EQ(static_cast<int>(cfg.boundedSpanStopTest()), static_cast<int>(s));
    }
    for (Empty e : { Empty::E3, Empty::E2, Empty::E1 }) {
        cfg.setBoundedSpanEmptyStep(e);
        EXPECT_EQ(static_cast<int>(cfg.boundedSpanEmptyStep()), static_cast<int>(e));
    }
    muse::settings()->rollbackTransaction(false);

    EXPECT_EQ(static_cast<int>(cfg.boundedSpanStopTest()), static_cast<int>(def.stopTest));
    EXPECT_EQ(cfg.boundedSpanStepBars(), def.stepBars);
    EXPECT_EQ(static_cast<int>(cfg.boundedSpanEmptyStep()), static_cast<int>(def.emptyStep));
    EXPECT_EQ(cfg.boundedSpanLimitBars(), def.limitBars);
}
