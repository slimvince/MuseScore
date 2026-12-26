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

// The reader of notated marks (notemodel/notatedmarks.h; fix plan run 12, piece R).
//
// The fixture nm_marks.mscx: 7 bars of 4/4 (1920 ticks each), two staves of one part each.
//   bar 1 (0)      tempo text "Allegro"; staff text "ritmico" (no tempo); staff 1: a damper pedal from 960
//   bar 2 (1920)   staff 0: a breath mark after the first half note, a fermata on the second, tied into bar 3;
//                  the pedal held throughout; a double bar line at the end
//   bar 3 (3840)   staff 1: the pedal changes; staff 0: a sostenuto pedal over the second half;
//                  staff 1: a fermata on the bar line at the end
//   bar 4 (5760)   a start repeat; both staves change to two sharps; an end-repeat bar line in the middle of the bar;
//                  staff text "poco ritard." there
//   bar 5 (7680)   both staves rest in the second half, staff 0 with a fermata and a caesura; an end repeat, twice
//   bar 6 (9600)   a ritardando line to the start of bar 7; staff text "a tempo" after the bar's last note
//   bar 7 (11520)  the final bar line at 13440

#include <gtest/gtest.h>

#include <algorithm>
#include <set>
#include <string>
#include <vector>

#include "composing/analysis/notemodel/notatedmarks.h"
#include "composing/analysis/notemodel/note_model.h"

#include "engraving/dom/factory.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/spanner.h"
#include "engraving/dom/stafftext.h"
#include "engraving/dom/tempotext.h"
#include "engraving/tests/utils/scorerw.h"

namespace nm = mu::composing::analysis::notemodel;
using mu::engraving::BarLineType;
using mu::engraving::GradualTempoChangeType;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;
using Kind = nm::NotatedMarkKind;

namespace {
constexpr int kBar = 1920;
constexpr int kHalf = 960;
constexpr int kEnd = 7 * kBar;

struct Fixture {
    MasterScore* score = ScoreRW::readScore(u"data/nm_marks.mscx");

    Fixture() = default;
    ~Fixture() { delete score; }
    Fixture(const Fixture&) = delete;
    Fixture& operator=(const Fixture&) = delete;
};

std::vector<nm::NotatedMark> ofKind(const nm::NotatedMarks& all, Kind kind)
{
    std::vector<nm::NotatedMark> out;
    std::copy_if(all.marks.begin(), all.marks.end(), std::back_inserter(out),
                 [kind](const nm::NotatedMark& m) { return m.kind == kind; });
    return out;
}

const nm::ChangePoint* pointAt(const nm::NotatedMarks& all, int tick)
{
    for (const nm::ChangePoint& p : all.changePoints) {
        if (p.tick == tick) {
            return &p;
        }
    }
    return nullptr;
}

bool hasSpan(const nm::NotatedMark& m)
{
    return m.kind == Kind::Pedal || (m.kind == Kind::Tempo && m.endTick != m.tick);
}
} // namespace

TEST(Composing_NotatedMarksTests, FermatasWithTheirStaffAndWhatTheyStandOn)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const std::vector<nm::NotatedMark> fermatas = ofKind(nm::readNotatedMarks(f.score), Kind::Fermata);
    ASSERT_EQ(fermatas.size(), 3u);

    EXPECT_EQ(fermatas[0].tick, kBar + kHalf);
    EXPECT_EQ(fermatas[0].staff, 0) << "on one staff only";
    EXPECT_EQ(fermatas[0].voice, 0);
    EXPECT_EQ(fermatas[0].attachment, nm::MarkAttachment::Notes);
    EXPECT_EQ(fermatas[0].endTick, 2 * kBar + kHalf) << "the release of the tied note";

    EXPECT_EQ(fermatas[1].tick, 3 * kBar);
    EXPECT_EQ(fermatas[1].staff, 1);
    EXPECT_EQ(fermatas[1].attachment, nm::MarkAttachment::BarLine);

    EXPECT_EQ(fermatas[2].tick, 4 * kBar + kHalf);
    EXPECT_EQ(fermatas[2].staff, 0);
    EXPECT_EQ(fermatas[2].attachment, nm::MarkAttachment::Rest);
    EXPECT_EQ(fermatas[2].endTick, 5 * kBar) << "the end of the rest";
}

TEST(Composing_NotatedMarksTests, BreathMarkAndCaesura)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const nm::NotatedMarks all = nm::readNotatedMarks(f.score);
    const std::vector<nm::NotatedMark> breaths = ofKind(all, Kind::BreathMark);
    ASSERT_EQ(breaths.size(), 1u);
    EXPECT_EQ(breaths[0].tick, kBar + kHalf);
    EXPECT_EQ(breaths[0].staff, 0);
    const std::vector<nm::NotatedMark> caesuras = ofKind(all, Kind::Caesura);
    ASSERT_EQ(caesuras.size(), 1u);
    EXPECT_EQ(caesuras[0].tick, 5 * kBar);
    EXPECT_EQ(caesuras[0].staff, 0);
}

TEST(Composing_NotatedMarksTests, BarLinesThatAreNotNormalOnes)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const std::vector<nm::NotatedMark> bars = ofKind(nm::readNotatedMarks(f.score), Kind::BarLine);
    struct Expected { int tick; BarLineType type; int repeatCount; bool drawnByLayout; };
    const std::vector<Expected> expected {
        { 2 * kBar, BarLineType::DOUBLE, 0, false },
        { 3 * kBar, BarLineType::DOUBLE, 0, true },                // before the new key signature, by the style
        { 3 * kBar, BarLineType::START_REPEAT, 0, false },
        { 3 * kBar + kHalf, BarLineType::END_REPEAT, 0, false },   // inside bar 4
        { 5 * kBar, BarLineType::END_REPEAT, 2, false },
        { kEnd, BarLineType::END, 0, true },
    };
    ASSERT_EQ(bars.size(), expected.size());
    for (size_t i = 0; i < bars.size(); ++i) {
        EXPECT_EQ(bars[i].tick, expected[i].tick) << i;
        EXPECT_EQ(bars[i].barLineType, expected[i].type) << i;
        EXPECT_EQ(bars[i].repeatCount, expected[i].repeatCount) << i;
        EXPECT_EQ(bars[i].drawnByLayout, expected[i].drawnByLayout) << i;
        EXPECT_EQ(bars[i].staff, -1) << i << ": the same on every staff";
    }
}

TEST(Composing_NotatedMarksTests, TempoMarksAndTheWordsForSlowing)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const std::vector<nm::NotatedMark> tempi = ofKind(nm::readNotatedMarks(f.score), Kind::Tempo);
    ASSERT_EQ(tempi.size(), 4u) << "\"ritmico\" is no tempo mark";

    EXPECT_EQ(tempi[0].tick, 0);
    EXPECT_EQ(tempi[0].text, "Allegro");
    EXPECT_EQ(tempi[0].staff, -1) << "a tempo text is the whole texture's";
    EXPECT_FALSE(tempi[0].recognizedByWords);
    EXPECT_EQ(tempi[0].tempoChange, GradualTempoChangeType::Undefined);

    EXPECT_EQ(tempi[1].tick, 3 * kBar + kHalf);
    EXPECT_EQ(tempi[1].text, "poco ritard.");
    EXPECT_EQ(tempi[1].staff, 0);
    EXPECT_TRUE(tempi[1].recognizedByWords);
    EXPECT_EQ(tempi[1].tempoChange, GradualTempoChangeType::Ritardando);

    EXPECT_EQ(tempi[2].tick, 5 * kBar);
    EXPECT_EQ(tempi[2].endTick, 6 * kBar);
    EXPECT_FALSE(tempi[2].recognizedByWords);
    EXPECT_EQ(tempi[2].tempoChange, GradualTempoChangeType::Ritardando);

    EXPECT_EQ(tempi[3].tick, 6 * kBar) << "written at the end of bar 6";
    EXPECT_EQ(tempi[3].text, "a tempo");
    EXPECT_EQ(tempi[3].tempoChange, GradualTempoChangeType::Undefined);
}

// "senza" (without) or "non" (not) directly before the word denies the slowing or quickening (OI-489). The texts are
// ones found in the corpora (Liszt, Mahler, Rachmaninoff) and made ones for the cases that are not denied. Each is put
// on bar 2, where the fixture has no text.
TEST(Composing_NotatedMarksTests, ADeniedSlowingIsNoSlowing)
{
    struct Case { const char16_t* text; bool tempoText; bool mark; GradualTempoChangeType change; };
    const std::vector<Case> cases {
        { u"senza rallentare", false, false, GradualTempoChangeType::Undefined },
        { u"Senza rit.", false, false, GradualTempoChangeType::Undefined },
        { u"non riten.\nnicht zurückhaltend", false, false, GradualTempoChangeType::Undefined },
        { u"non accel.", false, false, GradualTempoChangeType::Undefined },
        { u"senza rallentare", true, true, GradualTempoChangeType::Undefined },        // a tempo text is a mark by itself
        { u"a tempo (senza rit.)", false, true, GradualTempoChangeType::Undefined },   // "tempo" still counts
        { u"senza rit., poi accel.", false, true, GradualTempoChangeType::Accelerando },
        { u"non legato, rit.", false, true, GradualTempoChangeType::Ritardando },      // "non" denies another word
        { u"rallentare", false, true, GradualTempoChangeType::Rallentando },
        { u"senza tempo", false, true, GradualTempoChangeType::Undefined },            // free time: no slowing word
    };
    for (const Case& c : cases) {
        const std::string name = muse::String(c.text).toStdString();
        const Fixture f;
        ASSERT_TRUE(f.score);
        mu::engraving::Measure* bar2 = f.score->firstMeasure()->nextMeasure();
        ASSERT_TRUE(bar2);
        mu::engraving::Segment* segment = bar2->first(mu::engraving::SegmentType::ChordRest);
        ASSERT_TRUE(segment);
        mu::engraving::TextBase* text = nullptr;
        if (c.tempoText) {
            text = mu::engraving::Factory::createTempoText(segment);
        } else {
            text = mu::engraving::Factory::createStaffText(segment);
        }
        text->setTrack(0);
        text->setPlainText(muse::String(c.text));
        segment->add(text);

        const std::vector<nm::NotatedMark> tempi = ofKind(nm::readNotatedMarks(f.score, kBar, 2 * kBar), Kind::Tempo);
        ASSERT_EQ(tempi.size(), c.mark ? 1u : 0u) << name;
        if (c.mark) {
            EXPECT_EQ(tempi[0].tick, kBar) << name;
            EXPECT_EQ(tempi[0].tempoChange, c.change) << name;
            EXPECT_EQ(tempi[0].recognizedByWords, !c.tempoText) << name;
        }
    }
}

// The words for slowing that no other test names, each as staff text on bar 2, where the fixture has no text.
TEST(Composing_NotatedMarksTests, EveryWordForSlowingIsKnown)
{
    struct Case { const char16_t* text; GradualTempoChangeType change; };
    const std::vector<Case> cases {
        { u"allargando", GradualTempoChangeType::Allargando },
        { u"allarg.", GradualTempoChangeType::Allargando },
        { u"calando", GradualTempoChangeType::Calando },
        { u"lentando", GradualTempoChangeType::Lentando },
        { u"morendo", GradualTempoChangeType::Morendo },
        { u"smorzando", GradualTempoChangeType::Smorzando },
        { u"smorz.", GradualTempoChangeType::Smorzando },
    };
    for (const Case& c : cases) {
        const std::string name = muse::String(c.text).toStdString();
        const Fixture f;
        ASSERT_TRUE(f.score);
        mu::engraving::Segment* segment
            = f.score->firstMeasure()->nextMeasure()->first(mu::engraving::SegmentType::ChordRest);
        ASSERT_TRUE(segment);
        mu::engraving::TextBase* text = mu::engraving::Factory::createStaffText(segment);
        text->setTrack(0);
        text->setPlainText(muse::String(c.text));
        segment->add(text);

        const std::vector<nm::NotatedMark> tempi = ofKind(nm::readNotatedMarks(f.score, kBar, 2 * kBar), Kind::Tempo);
        ASSERT_EQ(tempi.size(), 1u) << name;
        EXPECT_EQ(tempi[0].tick, kBar) << name;
        EXPECT_EQ(tempi[0].tempoChange, c.change) << name;
        EXPECT_TRUE(tempi[0].recognizedByWords) << name;
    }
}

TEST(Composing_NotatedMarksTests, AKeySignatureChangeInMidScoreOnEachStaff)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const std::vector<nm::NotatedMark> changes = ofKind(nm::readNotatedMarks(f.score), Kind::KeySignatureChange);
    ASSERT_EQ(changes.size(), 2u) << "none at the start of the score or of a system";
    for (int staff : { 0, 1 }) {
        EXPECT_EQ(changes[static_cast<size_t>(staff)].tick, 3 * kBar);
        EXPECT_EQ(changes[static_cast<size_t>(staff)].staff, staff);
    }
}

TEST(Composing_NotatedMarksTests, PedalMarksWithTheirSpansAndAChangeAsTwo)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const std::vector<nm::NotatedMark> pedals = ofKind(nm::readNotatedMarks(f.score), Kind::Pedal);
    ASSERT_EQ(pedals.size(), 3u);
    EXPECT_EQ(pedals[0].tick, kHalf);
    EXPECT_EQ(pedals[0].endTick, 2 * kBar);
    EXPECT_EQ(pedals[1].tick, 2 * kBar);
    EXPECT_EQ(pedals[1].endTick, 3 * kBar);
    for (size_t i : { 0, 1 }) {
        EXPECT_EQ(pedals[i].staff, 1);
        EXPECT_EQ(pedals[i].pedal, nm::PedalKind::Damper);
    }
    EXPECT_EQ(pedals[2].tick, 2 * kBar + kHalf);
    EXPECT_EQ(pedals[2].endTick, 3 * kBar);
    EXPECT_EQ(pedals[2].staff, 0);
    EXPECT_EQ(pedals[2].pedal, nm::PedalKind::Sostenuto);
}

TEST(Composing_NotatedMarksTests, ChangePointsInsideAPedalAreHeldAndNoReleaseMoves)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const nm::NotatedMarks all = nm::readNotatedMarks(f.score);
    for (const nm::ChangePoint& p : all.changePoints) {
        EXPECT_EQ(p.pedalHeld(), kHalf <= p.tick && p.tick < 3 * kBar) << p.tick;
        EXPECT_EQ(p.allSilent, p.tick == 4 * kBar + kHalf) << p.tick;
        for (int i : p.pedalMarks) {
            const nm::NotatedMark& pedal = all.marks[static_cast<size_t>(i)];
            EXPECT_EQ(pedal.kind, Kind::Pedal);
            EXPECT_TRUE(pedal.tick <= p.tick && p.tick < pedal.endTick) << p.tick;
        }
    }
    // the half notes of staff 1 end where they are written to, so the points between them are there
    ASSERT_TRUE(pointAt(all, kBar + kHalf));
    EXPECT_EQ(pointAt(all, kBar + kHalf)->pedalMarks.size(), 1u);
    ASSERT_TRUE(pointAt(all, 2 * kBar));
    EXPECT_EQ(pointAt(all, 2 * kBar)->pedalMarks.size(), 1u) << "at the change only the new pedal";
    ASSERT_TRUE(pointAt(all, 2 * kBar + kHalf));
    EXPECT_EQ(pointAt(all, 2 * kBar + kHalf)->pedalMarks.size(), 2u);
}

TEST(Composing_NotatedMarksTests, ARangeInMidScoreGivesItsOwnMarksOnly)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const nm::NotatedMarks bar2 = nm::readNotatedMarks(f.score, kBar, 2 * kBar);
    EXPECT_EQ(bar2.startTick, kBar);
    EXPECT_EQ(bar2.endTick, 2 * kBar);
    ASSERT_EQ(bar2.marks.size(), 4u) << "pedal, fermata, breath mark, double bar line";
    // the pedal began before the range and has its own whole span; the next one begins at the range's end
    EXPECT_EQ(bar2.marks[0].kind, Kind::Pedal);
    EXPECT_EQ(bar2.marks[0].tick, kHalf);
    EXPECT_EQ(bar2.marks[0].endTick, 2 * kBar);
    EXPECT_EQ(bar2.marks[1].kind, Kind::Fermata);
    EXPECT_EQ(bar2.marks[1].endTick, 2 * kBar + kHalf) << "the tie is followed out of the range";
    EXPECT_EQ(bar2.marks[2].kind, Kind::BreathMark);
    EXPECT_EQ(bar2.marks[3].kind, Kind::BarLine);
    for (const nm::ChangePoint& p : bar2.changePoints) {
        EXPECT_TRUE(kBar <= p.tick && p.tick < 2 * kBar) << p.tick;
        EXPECT_TRUE(p.pedalHeld()) << p.tick;
    }

    const nm::NotatedMarks bar7 = nm::readNotatedMarks(f.score, 6 * kBar, kEnd);
    ASSERT_EQ(bar7.marks.size(), 1u) << "the ritardando ended where this range starts";
    EXPECT_EQ(bar7.marks[0].kind, Kind::BarLine);

    EXPECT_TRUE(nm::readNotatedMarks(f.score, kBar, kBar).marks.empty());
    EXPECT_TRUE(nm::readNotatedMarks(nullptr).marks.empty());
}

// Every mark is in exactly one of two ranges side by side; a pedal or tempo line in each range it overlaps.
TEST(Composing_NotatedMarksTests, RangesSideBySideGiveEveryMarkOnce)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const nm::NotatedMarks all = nm::readNotatedMarks(f.score);
    for (int step : { kBar, kHalf, 480, 2 * kBar + 480 }) {
        size_t found = 0;
        for (int from = 0; from < kEnd; from += step) {
            const int to = std::min(from + step, kEnd);
            const nm::NotatedMarks part = nm::readNotatedMarks(f.score, from, to);
            for (const nm::NotatedMark& m : part.marks) {
                EXPECT_EQ(std::count(all.marks.begin(), all.marks.end(), m), 1) << m.tick << " in " << from;
                found += hasSpan(m) ? 0 : 1;
            }
            for (const nm::NotatedMark& m : all.marks) {
                if (hasSpan(m)) {
                    EXPECT_EQ(std::count(part.marks.begin(), part.marks.end(), m), m.tick < to && m.endTick > from ? 1 : 0)
                        << m.tick << " in " << from;
                }
            }
        }
        EXPECT_EQ(static_cast<int>(found), std::count_if(all.marks.begin(), all.marks.end(),
                                                         [](const nm::NotatedMark& m) { return !hasSpan(m); }))
            << "in steps of " << step;
    }
}

TEST(Composing_NotatedMarksTests, TheMarksAloneAreTheSameAndReadNoNote)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    for (int step : { kEnd, kBar, 480 }) {
        for (int from = 0; from < kEnd; from += step) {
            nm::ReadRecorder recorder;
            const nm::NotatedMarks alone = nm::readMarksOnly(f.score, from, from + step);
            EXPECT_EQ(recorder.record().at(nm::ReadPlace::NoteWalk).entries, 0u) << from;
            const nm::NotatedMarks full = nm::readNotatedMarks(f.score, from, from + step);
            EXPECT_EQ(alone.startTick, full.startTick);
            EXPECT_EQ(alone.endTick, full.endTick);
            EXPECT_TRUE(alone.marks == full.marks) << from;
            EXPECT_TRUE(alone.changePoints.empty());
        }
    }
    EXPECT_TRUE(nm::readMarksOnly(nullptr, 0, kEnd).marks.empty());
    EXPECT_TRUE(nm::readMarksOnly(f.score, kBar, kBar).marks.empty());
}

TEST(Composing_NotatedMarksTests, OnlyTheMeasuresOfTheRangeAreRead)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    nm::ReadRecorder recorder;
    nm::readNotatedMarks(f.score, 3 * kBar + 480, 4 * kBar + 480);
    nm::ReadRecord part = recorder.take();
    EXPECT_EQ(part.at(nm::ReadPlace::MarkWalk).ticks, (std::set<int> { 3 * kBar, 4 * kBar }));
    for (int tick : part.at(nm::ReadPlace::NoteWalk).ticks) {
        EXPECT_TRUE(3 * kBar <= tick && tick < 5 * kBar) << tick;
    }
    nm::readNotatedMarks(f.score);
    EXPECT_EQ(recorder.take().at(nm::ReadPlace::MarkWalk).ticks.size(), 7u);
}
