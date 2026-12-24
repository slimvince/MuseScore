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

// The FACTS OF A PASSAGE (fix plan run 11, piece P; cowork_bounded_context_design.md §3): what
// joint::buildAdapterFacts gives for a tick range. Pinned here: (a) field for field the whole score's facts of the
// range's events, with the notes that sound into it; (b) what a held note reaches; (c) the bars and their ticks;
// (d) the growth of a selection that begins and ends inside a bar; (e) the pickup and the score's ends; (f) the edge
// duties. What a passage READS is joint_passage_guard_tests.cpp's.
//
// The fixture jp_irregular.mscx, two staves: a pickup (bar 0), a tie inside bar 1, bar 2 split 3/4 + 1/4 with a tie
// over the split, a grace note and a rest in bar 3, a tie from bar 3 into bar 4, bars 4 and 5 in 6/8, 4/4 again from
// bar 6, a silent bar 7, a silent last bar 10. No staff has two notes of one onset and pitch, whose order the
// adapter's sorts do not promise to keep.

#include <gtest/gtest.h>

#include <algorithm>
#include <map>
#include <set>
#include <string>
#include <tuple>
#include <vector>

#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/joint/jointfactadapter.h"

#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/tests/utils/scorerw.h"

namespace joint = mu::composing::analysis::joint;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;

namespace {
constexpr int kBeat = 480;

auto noteFields(const joint::NoteRec& n)
{
    return std::make_tuple(n.onset, n.dur, n.pc, n.midi, n.lof, n.part, n.measure, n.mc, n.ap, n.dp, n.tied, n.ferm,
                           n.beat);
}

auto eventFields(const joint::EventRec& e)
{
    return std::make_tuple(e.start, e.end, e.measure, e.mc, e.ferm, e.beat);
}

// The whole score's facts cut to the events that overlap [start, end), with the notes that sound in them. The pickup's
// notes, which no factor reads, stay only when the range takes in the whole score.
joint::Piece cutWithHeldNotes(const joint::Piece& whole, int start, int end, bool wholeScore)
{
    joint::Piece p;
    p.stem = whole.stem;
    p.nQuarter = whole.nQuarter;
    for (const joint::EventRec& e : whole.events) {
        if (e.start < end && e.end > start) {
            p.events.push_back(e);
        }
    }
    for (const joint::NoteRec& n : whole.notes) {
        if (!p.events.empty() && n.onset < p.events.back().end && n.onset + n.dur > p.events.front().start
            && (n.measure != 0 || wholeScore)) {
            p.notes.push_back(n);
        }
    }
    p.prepare();
    return p;
}

void expectSamePiece(const joint::Piece& a, const joint::Piece& b, const std::string& ctx)
{
    EXPECT_EQ(a.stem, b.stem) << ctx;
    EXPECT_EQ(a.nQuarter, b.nQuarter) << ctx;
    ASSERT_EQ(a.events.size(), b.events.size()) << ctx;
    ASSERT_EQ(a.notes.size(), b.notes.size()) << ctx;
    for (size_t e = 0; e < a.events.size(); ++e) {
        EXPECT_EQ(eventFields(a.events[e]), eventFields(b.events[e])) << ctx << " event " << e;
    }
    for (size_t n = 0; n < a.notes.size(); ++n) {
        EXPECT_EQ(noteFields(a.notes[n]), noteFields(b.notes[n])) << ctx << " note " << n;
    }
    EXPECT_EQ(a.notesByEvent, b.notesByEvent) << ctx;
    EXPECT_EQ(a.evBass, b.evBass) << ctx;
    EXPECT_EQ(a.evOnsetPcs, b.evOnsetPcs) << ctx;
    EXPECT_EQ(a.evFermCtx, b.evFermCtx) << ctx;
    EXPECT_EQ(a.liveNotes, b.liveNotes) << ctx;
}

struct Loaded {
    MasterScore* score;
    joint::AdapterFacts whole;

    explicit Loaded(const char16_t* file, const std::set<size_t>& excludeStaves = {})
        : score(ScoreRW::readScore(file))
    {
        whole = joint::buildAdapterFacts(score, "passage", excludeStaves);
    }

    ~Loaded() { delete score; }
    Loaded(const Loaded&) = delete;
    Loaded& operator=(const Loaded&) = delete;

    joint::AdapterFacts passage(int start, int end, const std::set<size_t>& excludeStaves = {}) const
    {
        return joint::buildAdapterFacts(score, "passage", joint::AnalysisSpan::ticks(start, end), excludeStaves);
    }
};

void expectPassageIsTheCut(const Loaded& s, int start, int end, const std::set<size_t>& excludeStaves,
                           const std::string& ctx)
{
    const joint::AdapterFacts p = s.passage(start, end, excludeStaves);
    ASSERT_TRUE(p.ok) << ctx << ": " << p.error;
    EXPECT_EQ(p.sigFifths, s.whole.sigFifths) << ctx;
    EXPECT_EQ(p.declaredMode, s.whole.declaredMode) << ctx;
    EXPECT_EQ(p.meterBeats, s.whole.meterBeats) << ctx;
    EXPECT_EQ(p.meterBeatType, s.whole.meterBeatType) << ctx;
    EXPECT_EQ(p.multiMeter, s.whole.multiMeter) << ctx;
    const joint::Piece& whole = s.whole.piece;
    const bool takesInBothEnds = start < s.score->firstMeasure()->endTick().ticks()
                                 && end > s.score->lastMeasure()->tick().ticks();
    const bool everyEvent = whole.events.front().end > start && whole.events.back().start < end;
    expectSamePiece(p.piece, cutWithHeldNotes(whole, start, end, takesInBothEnds && everyEvent), ctx);
    EXPECT_EQ(p.reachesStart && p.reachesEnd, takesInBothEnds && everyEvent) << ctx;
}
} // namespace

// ── (a) every range between two events a few apart, on barlines and off them, and edges inside events ────────
TEST(JointPassageFactsTests, APassagesFactsAreTheWholeScoresCutToIt)
{
    for (const char16_t* file : { u"data/jp_irregular.mscx", u"data/jp_passage.mscx", u"data/pb_chorale.mscx",
                                  u"data/eb_dense.mscx", u"data/eb_steps.mscx", u"data/eb_pedal.mscx",
                                  u"data/eb_compound.mscx", u"data/nm_tie_chain.mscx", u"data/nm_long_sustain.mscx",
                                  u"data/nm_two_staff.mscx", u"data/nm_slice_held_melody.mscx",
                                  u"data/reachback_anchor.mscx" }) {
        const Loaded s(file);
        const std::string name = muse::String(file).toStdString();
        ASSERT_TRUE(s.whole.ok) << name << ": " << s.whole.error;
        const std::vector<joint::EventRec>& events = s.whole.piece.events;
        ASSERT_FALSE(events.empty()) << name;
        for (size_t i = 0; i < events.size(); ++i) {
            for (size_t n : { 1, 2, 5, 17, 1000 }) {
                const int start = events[i].start;
                const int end = events[std::min(i + n, events.size()) - 1].end;
                expectPassageIsTheCut(s, start, end, {}, name + " " + std::to_string(start) + " to " + std::to_string(end));
                if (n == 2) {
                    expectPassageIsTheCut(s, start + 30, end - 30, {}, name + " inside " + std::to_string(start));
                }
            }
        }
        expectPassageIsTheCut(s, 0, s.score->endTick().ticks(), {}, name + " all");
    }
}

TEST(JointPassageFactsTests, AnExcludedStaffStaysOut)
{
    const std::set<size_t> bass { size_t(3) };
    const Loaded s(u"data/pb_chorale.mscx", bass);
    ASSERT_TRUE(s.whole.ok) << s.whole.error;
    for (int start = 0; start + 4 * kBeat <= s.score->endTick().ticks(); start += kBeat) {
        expectPassageIsTheCut(s, start, start + 4 * kBeat, bass, "from " + std::to_string(start));
    }
}

// ── (b) a click on the melody over a held bass ───────────────────────────────────────────────────────────────
TEST(JointPassageFactsTests, ANoteSoundingInReachesTheContextNotTheEvent)
{
    const Loaded s(u"data/jp_passage.mscx");
    ASSERT_TRUE(s.whole.ok);
    // bar 1, beat 2: E4 over the C2 half note that began the bar; beat 4 begins nothing in the bass either
    const joint::AdapterFacts p = s.passage(kBeat, 2 * kBeat);
    ASSERT_TRUE(p.ok) << p.error;
    ASSERT_EQ(p.piece.events.size(), 1u);
    ASSERT_EQ(p.piece.notes.size(), 2u);
    EXPECT_EQ(p.piece.notes[0].midi, 36);
    EXPECT_EQ(p.piece.notes[0].onset, 0) << "a held note keeps its real onset";
    EXPECT_EQ(p.piece.notes[1].midi, 64);
    EXPECT_EQ(p.piece.notesByEvent[0], std::vector<int>{ 1 }) << "the event's own notes are those that begin in it";
    EXPECT_EQ(p.piece.evBass[0], std::optional<int>(4));
    EXPECT_EQ(p.piece.overlapPcs(0, 1), static_cast<joint::PcMask>((1u << 0) | (1u << 4)));
    EXPECT_EQ(p.piece.approachWindowPcs(0), static_cast<joint::PcMask>(1u << 0));
}

// ── (c) the bars ─────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointPassageFactsTests, TheTicksOfABarHoldItsEvents)
{
    for (const char16_t* file : { u"data/jp_irregular.mscx", u"data/jp_passage.mscx", u"data/pb_chorale.mscx" }) {
        const Loaded s(file);
        const std::string name = muse::String(file).toStdString();
        ASSERT_TRUE(s.whole.ok) << name;
        const joint::ScoreBars bars = joint::scoreBars(s.score);
        EXPECT_EQ(bars.first, 1) << name;
        EXPECT_EQ(bars.startTick, 0) << name;
        EXPECT_EQ(bars.endTick, s.score->endTick().ticks()) << name;
        for (const joint::EventRec& e : s.whole.piece.events) {
            EXPECT_LE(joint::barStartTick(s.score, e.measure), e.start) << name << " bar " << e.measure;
            EXPECT_GE(joint::barStartTick(s.score, e.measure + 1), e.end) << name << " bar " << e.measure;
            EXPECT_LE(e.measure, bars.last) << name;
        }
        EXPECT_EQ(joint::barStartTick(s.score, bars.last + 1), bars.endTick) << name;
        EXPECT_EQ(joint::barStartTick(s.score, -3), 0) << name;
    }
    const Loaded irregular(u"data/jp_irregular.mscx");
    EXPECT_EQ(joint::scoreBars(irregular.score).last, 10) << "the silent last bar counts";
    EXPECT_EQ(joint::barStartTick(irregular.score, 1), kBeat) << "bar 1 follows the pickup";
}

// ── (d) a selection inside a bar: step 0 is the selection, then whole bars ───────────────────────────────────
TEST(JointPassageFactsTests, AGrowthStartsFromTheTicksItWasGiven)
{
    const Loaded s(u"data/jp_passage.mscx");
    ASSERT_TRUE(s.whole.ok);
    // the second beat of bar 12: a click on one note
    const int bar12 = joint::barStartTick(s.score, 12);
    std::vector<joint::BoundedSpanStep> steps;
    const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(
        s.score, "click", bar12 + kBeat, bar12 + 2 * kBeat,
        { joint::BoundedSpanStopTest::B, 1, joint::BoundedSpanEmptyStep::E1, 8 }, {},
        [&](const joint::BoundedSpanStep& step) { steps.push_back(step); });
    ASSERT_TRUE(r.ok) << r.error;
    ASSERT_GE(steps.size(), 3u);
    EXPECT_EQ(steps[0].spanStartTick, bar12 + kBeat) << "not moved to the barline";
    EXPECT_EQ(steps[0].spanEndTick, bar12 + 2 * kBeat);
    EXPECT_EQ(steps[0].events, 1);
    for (int k = 1; k < static_cast<int>(steps.size()); ++k) {
        EXPECT_EQ(steps[static_cast<size_t>(k)].spanStartTick, joint::barStartTick(s.score, 12 - k)) << k;
        EXPECT_EQ(steps[static_cast<size_t>(k)].spanEndTick, joint::barStartTick(s.score, 12 + k + 1)) << k;
        EXPECT_EQ(steps[static_cast<size_t>(k)].span.barLo, 12 - k) << k;
        EXPECT_EQ(steps[static_cast<size_t>(k)].span.barHi, 12 + k) << k;
    }
    EXPECT_EQ(r.record.spanStartTick, bar12 + kBeat);
    EXPECT_EQ(r.record.spanEndTick, bar12 + 2 * kBeat);
}

// ── (e) the pickup and the ends ──────────────────────────────────────────────────────────────────────────────
TEST(JointPassageFactsTests, ThePickupAndTheSilentLastBar)
{
    const Loaded s(u"data/jp_irregular.mscx");
    ASSERT_TRUE(s.whole.ok);
    EXPECT_TRUE(s.whole.reachesStart && s.whole.reachesEnd);

    const joint::AdapterFacts pickup = s.passage(0, kBeat);
    ASSERT_EQ(pickup.piece.events.size(), 1u);
    EXPECT_EQ(pickup.piece.events[0].measure, 0);
    EXPECT_TRUE(pickup.piece.notes.empty()) << "a pickup's notes are read by no factor";
    EXPECT_TRUE(pickup.reachesStart);
    EXPECT_FALSE(pickup.reachesEnd);

    // bar 1 widened by one bar takes in the pickup; the growth ends when it has taken in the silent last bar
    std::vector<joint::BoundedSpanStep> steps;
    const joint::SpanAnalysis changing = [&](const joint::AdapterFacts& facts) {
        joint::NotationRecordResult r;
        joint::RecordSegment segment;
        segment.startTick = facts.piece.events.front().start;
        segment.endTick = facts.piece.events.back().end;
        segment.tonicPc = static_cast<int>(steps.size()) % 2;
        r.record.segments.push_back(segment);
        r.record.slices.emplace_back();
        r.ok = true;
        return r;
    };
    const joint::BoundedSpanResult r = joint::growBoundedSpan(
        s.score, "ends", kBeat, 5 * kBeat, { joint::BoundedSpanStopTest::A, 1, joint::BoundedSpanEmptyStep::E1, 32 }, {},
        changing, [&](const joint::BoundedSpanStep& step) { steps.push_back(step); });
    ASSERT_TRUE(r.ok) << r.error;
    EXPECT_EQ(static_cast<int>(r.ending), static_cast<int>(joint::BoundedSpanEnding::WholeScore));
    ASSERT_EQ(steps.size(), 10u);
    EXPECT_FALSE(steps[0].span.reachesStart);
    EXPECT_TRUE(steps[1].span.reachesStart);
    EXPECT_EQ(steps[1].spanStartTick, 0);
    EXPECT_FALSE(steps[8].span.reachesEnd) << "bars 1 to 9: bar 10 was not read, so its silence is not known";
    EXPECT_TRUE(steps[9].span.reachesEnd);
    EXPECT_EQ(steps[8].spanEndTick, steps[9].spanEndTick);
}

// ── (f) ──────────────────────────────────────────────────────────────────────────────────────────────────────
TEST(JointPassageFactsTests, EdgeDuties)
{
    const Loaded s(u"data/jp_irregular.mscx");
    ASSERT_TRUE(s.whole.ok);
    const int end = s.score->endTick().ticks();
    const int bar7 = joint::barStartTick(s.score, 7);
    const int bar8 = joint::barStartTick(s.score, 8);
    for (const std::pair<int, int>& silent : { std::pair<int, int>{ bar7, bar8 }, { end, end + kBeat }, { -kBeat, 0 } }) {
        const joint::AdapterFacts p = s.passage(silent.first, silent.second);
        EXPECT_TRUE(p.ok) << p.error;
        EXPECT_TRUE(p.piece.events.empty());
        EXPECT_TRUE(p.piece.notes.empty());
        EXPECT_EQ(p.sigFifths, s.whole.sigFifths);
    }
    for (const std::pair<int, int>& bad : { std::pair<int, int>{ kBeat, kBeat }, { kBeat, 0 } }) {
        const joint::AdapterFacts p = s.passage(bad.first, bad.second);
        EXPECT_FALSE(p.ok);
        EXPECT_FALSE(p.error.empty());
    }
    EXPECT_FALSE(joint::buildAdapterFacts(nullptr, "none", joint::AnalysisSpan::ticks(0, kBeat)).ok);
    EXPECT_FALSE(joint::buildScoreFacts(nullptr, "none").ok);
    const joint::AdapterFacts header = joint::buildScoreFacts(s.score, "passage");
    EXPECT_TRUE(header.ok);
    EXPECT_TRUE(header.piece.events.empty());
    EXPECT_EQ(header.meterBeats, s.whole.meterBeats);
    EXPECT_TRUE(header.multiMeter);
}
