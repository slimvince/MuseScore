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

// Joint estimator — the STATED SPAN of a produce request (fix plan run 10, piece B1; D-030, D-031). The score
// overload of joint::produceNotationRecord takes an AnalysisSpan: the whole score by name, or a tick range.
// Pinned here: (a) a range's record covers only its span, and is the decode of the sub-Piece of the events
// overlapping it, with the prior of the opening signature and declared mode only when it starts in the first
// measure; (b) an edge inside an event takes the whole event; (c) a range over every event gives the
// whole-score record; (d) the staff exclusion applies to a range too; (e) the edge duties (only rests, past
// the end, empty, inverted, a null score); (f) the two counters: a whole-score request and a range request
// are each counted in their own counter only; (g) the decode reads none of the notes the record carries for the
// chord track.
//
// Most records here are decodes of a few events of pb_chorale; one test decodes the whole of it, twice.

#include <gtest/gtest.h>

#include <cstdint>
#include <set>
#include <string>
#include <type_traits>
#include <vector>

#include "composing/analysis/joint/jointfactadapter.h"
#include "composing/analysis/joint/jointnotationproducer.h"

#include "engraving/dom/masterscore.h"
#include "engraving/tests/utils/scorerw.h"

namespace joint = mu::composing::analysis::joint;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;

// No caller can leave the span out: neither a default argument nor `{}` can make one.
static_assert(!std::is_default_constructible_v<joint::AnalysisSpan>);

namespace {
// Two records equal in every published field a span could change (the provenance block is compiled in).
void expectSameRecord(const joint::NotationRecord& a, const joint::NotationRecord& b, const std::string& ctx)
{
    EXPECT_EQ(a.spanStartTick, b.spanStartTick) << ctx;
    EXPECT_EQ(a.spanEndTick, b.spanEndTick) << ctx;
    EXPECT_EQ(a.sigFifths, b.sigFifths) << ctx;
    EXPECT_EQ(a.declaredMode, b.declaredMode) << ctx;
    ASSERT_EQ(a.segments.size(), b.segments.size()) << ctx;
    ASSERT_EQ(a.slices.size(), b.slices.size()) << ctx;
    for (size_t i = 0; i < a.segments.size(); ++i) {
        const joint::RecordSegment& x = a.segments[i];
        const joint::RecordSegment& y = b.segments[i];
        const std::string sc = ctx + " segment " + std::to_string(i);
        EXPECT_EQ(x.startTick, y.startTick) << sc;
        EXPECT_EQ(x.endTick, y.endTick) << sc;
        EXPECT_EQ(x.key, y.key) << sc;
        EXPECT_EQ(x.classKey, y.classKey) << sc;
        EXPECT_EQ(x.rootPc, y.rootPc) << sc;
        EXPECT_EQ(x.rootSpellingLof, y.rootSpellingLof) << sc;
        EXPECT_EQ(x.chordSymbol, y.chordSymbol) << sc;
        EXPECT_EQ(x.romanNumeral, y.romanNumeral) << sc;
        ASSERT_EQ(x.bassPerEvent.size(), y.bassPerEvent.size()) << sc;
        for (size_t e = 0; e < x.bassPerEvent.size(); ++e) {
            EXPECT_EQ(x.bassPerEvent[e].bassPc, y.bassPerEvent[e].bassPc) << sc;
        }
        EXPECT_EQ(a.slices[i].keyAxis.scores, b.slices[i].keyAxis.scores) << sc;
        EXPECT_EQ(a.slices[i].chordAxis.scores, b.slices[i].chordAxis.scores) << sc;
    }
    ASSERT_EQ(a.modalReading.size(), b.modalReading.size()) << ctx;
    for (size_t i = 0; i < a.modalReading.size(); ++i) {
        EXPECT_EQ(a.modalReading[i].startTick, b.modalReading[i].startTick) << ctx;
        EXPECT_EQ(a.modalReading[i].endTick, b.modalReading[i].endTick) << ctx;
    }
}

// The first and last event of the measure numbers [mLo, mHi], as the half-open range [lo, hi).
void eventsOfMeasures(const joint::Piece& p, int mLo, int mHi, int& lo, int& hi)
{
    lo = -1;
    hi = -1;
    for (int i = 0; i < static_cast<int>(p.events.size()); ++i) {
        const int m = p.events[static_cast<size_t>(i)].measure;
        if (mLo <= m && m <= mHi) {
            lo = lo < 0 ? i : lo;
            hi = i + 1;
        }
    }
}

struct Chorale {
    MasterScore* score = nullptr;
    joint::AdapterFacts facts;

    Chorale()
        : score(ScoreRW::readScore(u"data/pb_chorale.mscx"))
    {
        if (score) {
            facts = joint::buildAdapterFacts(score, "pb_chorale");
        }
    }

    ~Chorale() { delete score; }
    Chorale(const Chorale&) = delete;
    Chorale& operator=(const Chorale&) = delete;

    bool ok() const { return score && facts.ok; }
};
} // namespace

// ── (a) a range of measures: only its span, and the sub-Piece's decode ───────────────────────────────
TEST(JointSpanTests, RangeRecordCoversOnlyItsSpanAndIsTheSubPieceDecode)
{
    const Chorale c;
    ASSERT_TRUE(c.ok());
    const joint::Piece& whole = c.facts.piece;
    const int nEvents = static_cast<int>(whole.events.size());

    struct Range { int mLo; int mHi; };
    for (const Range& r : { Range{ 1, 1 }, Range{ 3, 4 }, Range{ 6, 6 } }) {
        const std::string ctx = "measures " + std::to_string(r.mLo) + "-" + std::to_string(r.mHi);
        int lo = 0;
        int hi = 0;
        eventsOfMeasures(whole, r.mLo, r.mHi, lo, hi);
        ASSERT_GE(lo, 0) << ctx;
        ASSERT_LT(hi - lo, nEvents) << ctx << ": the range must be a proper part of the score";
        const int start = whole.events[static_cast<size_t>(lo)].start;
        const int end = whole.events[static_cast<size_t>(hi - 1)].end;

        const joint::NotationRecordResult res
            = joint::produceNotationRecord(c.score, "pb_chorale", joint::AnalysisSpan::ticks(start, end));
        ASSERT_TRUE(res.ok) << ctx << ": " << res.error;

        // it covers its span and nothing outside it
        EXPECT_EQ(res.record.spanStartTick, start) << ctx;
        EXPECT_EQ(res.record.spanEndTick, end) << ctx;
        ASSERT_FALSE(res.record.segments.empty()) << ctx;
        EXPECT_EQ(res.record.segments.front().startTick, start) << ctx;
        EXPECT_EQ(res.record.segments.back().endTick, end) << ctx;

        // the sub-Piece: the span's events, and exactly the notes whose onset falls in it
        const joint::Piece sub = joint::subPieceOfEvents(whole, lo, hi);
        ASSERT_EQ(static_cast<int>(sub.events.size()), hi - lo) << ctx;
        size_t onsets = 0;
        for (const joint::NoteRec& n : whole.notes) {
            onsets += (n.measure != 0 && start <= n.onset && n.onset < end) ? 1 : 0;
        }
        EXPECT_EQ(sub.notes.size(), onsets) << ctx;

        // and the record is its decode, with the prior of the opening signature and declared mode for measure 1 only
        const joint::NotationRecordResult core
            = joint::produceNotationRecord(sub, c.facts.sigFifths, c.facts.declaredMode, r.mLo == 1);
        ASSERT_TRUE(core.ok) << ctx << ": " << core.error;
        expectSameRecord(res.record, core.record, ctx);
        EXPECT_EQ(res.record.sigFifths, c.facts.sigFifths) << ctx;
    }
}

// ── (b) an edge inside an event takes the whole event ────────────────────────────────────────────────
TEST(JointSpanTests, AnEdgeInsideAnEventTakesTheWholeEvent)
{
    const Chorale c;
    ASSERT_TRUE(c.ok());
    int lo = 0;
    int hi = 0;
    eventsOfMeasures(c.facts.piece, 3, 3, lo, hi);
    ASSERT_GE(lo, 0);
    ASSERT_GT(hi - lo, 1);
    const joint::EventRec& first = c.facts.piece.events[static_cast<size_t>(lo)];
    const joint::EventRec& last = c.facts.piece.events[static_cast<size_t>(hi - 1)];

    const joint::NotationRecordResult res = joint::produceNotationRecord(
        c.score, "pb_chorale", joint::AnalysisSpan::ticks(first.start + 1, last.start + 1));
    ASSERT_TRUE(res.ok) << res.error;
    EXPECT_EQ(res.record.spanStartTick, first.start);
    EXPECT_EQ(res.record.spanEndTick, last.end);

    // the end is exclusive: a range ending where the last event starts leaves that event out
    const joint::NotationRecordResult shorter = joint::produceNotationRecord(
        c.score, "pb_chorale", joint::AnalysisSpan::ticks(first.start, last.start));
    ASSERT_TRUE(shorter.ok) << shorter.error;
    EXPECT_EQ(shorter.record.spanStartTick, first.start);
    EXPECT_EQ(shorter.record.spanEndTick, last.start);
}

// ── (c) + (f) a range over every event is the whole-score record; the counters keep the two apart ────
TEST(JointSpanTests, FullRangeEqualsWholeScoreAndEachRequestCountsInItsOwnCounter)
{
    const Chorale c;
    ASSERT_TRUE(c.ok());
    const std::uint64_t whole0 = joint::notationRecordProduceCount();
    const std::uint64_t span0 = joint::notationRecordSpanProduceCount();

    const joint::NotationRecordResult whole
        = joint::produceNotationRecord(c.score, "pb_chorale", joint::AnalysisSpan::wholeScore());
    ASSERT_TRUE(whole.ok) << whole.error;
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 1u);
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, 0u);

    const joint::NotationRecordResult full = joint::produceNotationRecord(
        c.score, "pb_chorale",
        joint::AnalysisSpan::ticks(whole.record.spanStartTick, whole.record.spanEndTick));
    ASSERT_TRUE(full.ok) << full.error;
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 1u)
        << "a tick range is not a whole-score request, whatever it covers";
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, 1u);
    expectSameRecord(full.record, whole.record, "full range == whole score");

    // the facts->record core is not a request on a score: it counts in neither
    const joint::Piece one = joint::subPieceOfEvents(c.facts.piece, 0, 1);
    joint::produceNotationRecord(one, c.facts.sigFifths, c.facts.declaredMode);
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 1u);
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, 1u);
}

// ── (d) the staff exclusion applies to a range ───────────────────────────────────────────────────────
TEST(JointSpanTests, ExcludedStavesStayOutOfARange)
{
    const Chorale c;
    ASSERT_TRUE(c.ok());
    const std::set<size_t> bass { size_t(3) };
    const joint::AdapterFacts scoped = joint::buildAdapterFacts(c.score, "pb_chorale", bass);
    ASSERT_TRUE(scoped.ok) << scoped.error;
    int lo = 0;
    int hi = 0;
    eventsOfMeasures(scoped.piece, 3, 3, lo, hi);
    ASSERT_GE(lo, 0);

    const joint::NotationRecordResult res = joint::produceNotationRecord(
        c.score, "pb_chorale",
        joint::AnalysisSpan::ticks(scoped.piece.events[static_cast<size_t>(lo)].start,
                                   scoped.piece.events[static_cast<size_t>(hi - 1)].end),
        bass);
    ASSERT_TRUE(res.ok) << res.error;
    const joint::NotationRecordResult core = joint::produceNotationRecord(
        joint::subPieceOfEvents(scoped.piece, lo, hi), scoped.sigFifths, scoped.declaredMode, false);
    ASSERT_TRUE(core.ok) << core.error;
    expectSameRecord(res.record, core.record, "bass staff excluded");
}

// ── (g) the decode reads nothing of the notes the record carries for the chord track ─────────────────
// AdapterFacts::sounding taken away, or put wrong, changes no reading; the record hands on what it was given.
TEST(JointSpanTests, TheDecodeReadsNoneOfTheSoundingNotes)
{
    MasterScore* score = ScoreRW::readScore(u"data/rt_sounding.mscx");
    ASSERT_TRUE(score);
    // bars 4 and 5: under a sustain pedal struck two bars before, so `sounding` holds notes the decode's input does not
    const joint::AdapterFacts facts
        = joint::buildAdapterFacts(score, "rt_sounding", joint::AnalysisSpan::ticks(6240, 10080), {});
    ASSERT_TRUE(facts.ok) << facts.error;
    ASSERT_FALSE(facts.sounding.pedals.empty());
    ASSERT_LT(facts.sounding.notes.front().onset, 4320) << "from before the bar the decode's facts begin in";
    const joint::NotationRecordResult res = joint::produceSpanRecord(facts);
    ASSERT_TRUE(res.ok) << res.error;
    ASSERT_FALSE(res.record.segments.empty());
    EXPECT_EQ(res.record.sounding.notes.size(), facts.sounding.notes.size());

    joint::AdapterFacts without = facts;
    without.sounding = {};
    const joint::NotationRecordResult none = joint::produceSpanRecord(without);
    ASSERT_TRUE(none.ok) << none.error;
    EXPECT_TRUE(none.record.sounding.notes.empty());
    expectSameRecord(none.record, res.record, "no sounding notes");

    joint::AdapterFacts wrong = facts;
    for (auto& n : wrong.sounding.notes) {
        n.pitch += 1;
        n.tpc += 7;
        n.release += 480;
    }
    wrong.sounding.pedals.clear();
    const joint::NotationRecordResult other = joint::produceSpanRecord(wrong);
    ASSERT_TRUE(other.ok) << other.error;
    expectSameRecord(other.record, res.record, "wrong sounding notes");
    delete score;
}

// ── (e) + (f) the edge duties; a failed request is still counted, in its own counter ─────────────────
TEST(JointSpanTests, EdgeDuties)
{
    MasterScore* sc = ScoreRW::readScore(u"data/nm_slice_rest.mscx");
    ASSERT_TRUE(sc) << "failed to read nm_slice_rest.mscx";
    const joint::AdapterFacts fx = joint::buildAdapterFacts(sc, "rest");
    ASSERT_TRUE(fx.ok) << fx.error;
    // fixture precondition: a rest in every voice between the two events
    ASSERT_EQ(fx.piece.events.size(), 2u);
    const int gapStart = fx.piece.events[0].end;
    const int gapEnd = fx.piece.events[1].start;
    ASSERT_LT(gapStart, gapEnd);

    const std::uint64_t whole0 = joint::notationRecordProduceCount();
    const std::uint64_t span0 = joint::notationRecordSpanProduceCount();

    // only rests, and past the last note: ok, nothing to analyze
    const int past = fx.piece.events[1].end;
    for (const joint::AnalysisSpan& s : { joint::AnalysisSpan::ticks(gapStart, gapEnd),
                                          joint::AnalysisSpan::ticks(past, past + 480) }) {
        const joint::NotationRecordResult res = joint::produceNotationRecord(sc, "rest", s);
        EXPECT_TRUE(res.ok) << res.error;
        EXPECT_TRUE(res.record.segments.empty());
        EXPECT_TRUE(res.record.slices.empty());
    }

    // empty, inverted, and a null score: an unambiguous failure, no partial record
    for (const joint::AnalysisSpan& s : { joint::AnalysisSpan::ticks(0, 0), joint::AnalysisSpan::ticks(480, 0) }) {
        const joint::NotationRecordResult res = joint::produceNotationRecord(sc, "rest", s);
        EXPECT_FALSE(res.ok);
        EXPECT_FALSE(res.error.empty());
        EXPECT_TRUE(res.record.segments.empty());
    }
    EXPECT_FALSE(joint::produceNotationRecord(nullptr, "none", joint::AnalysisSpan::ticks(0, 480)).ok);
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, 5u);
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 0u);

    EXPECT_FALSE(joint::produceNotationRecord(nullptr, "none", joint::AnalysisSpan::wholeScore()).ok);
    EXPECT_EQ(joint::notationRecordSpanProduceCount() - span0, 5u);
    EXPECT_EQ(joint::notationRecordProduceCount() - whole0, 1u);
    delete sc;
}
