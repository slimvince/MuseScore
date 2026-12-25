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

// What sounds in a stretch of the music (recordTones), from the notes and pedal spans the notation record carries: the one
// source of tones for the record path's regions and for the chord track.
//
// The fixture rt_sounding.mscx: an upbeat of a quarter and nine bars of 4/4, one piano staff (and two empty chord-track
// staves, for notation/tests/notationimplode_sounding_tests.cpp).
//   upbeat (0)       G3 D4
//   bar 1 (480)      C3 E4, F4
//   bar 2 (2400)     A2 C4 E4 for a quarter, E4, C4; a sustain pedal from here to the start of bar 8
//   bars 3 to 5      E4 half, C4 half
//   bar 6 (10080)    E4 quarter, C4 quarter, E4 half
//   bar 7 (12000)    G3 B3 D4
//   bar 8 (13920)    D4 half, G4 half; second voice: B3 for a quarter, tied into bar 9, nothing written in between
//   bar 9 (15840)    D4 G4; second voice: B3 for a quarter

#include <gtest/gtest.h>

#include <vector>

#include "composing/analysis/engravingbridge/regiontonecollector.h"
#include "composing/analysis/joint/jointfactadapter.h"
#include "composing/analysis/joint/jointnotationproducer.h"
#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/section/sectionrecordadapter.h"

#include "engraving/dom/masterscore.h"
#include "engraving/dom/pitchspelling.h"
#include "engraving/tests/utils/scorerw.h"

namespace an = mu::composing::analysis;
namespace ebr = mu::composing::analysis::engravingbridge;
namespace joint = mu::composing::analysis::joint;
namespace nm = mu::composing::analysis::notemodel;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;

namespace {
constexpr int kBar = 1920;

ebr::WeighedNote note(int onset, int release, int pitch, int tpc, int staff = 0)
{
    ebr::WeighedNote n;
    n.onset = onset;
    n.release = release;
    n.duration = release - onset;
    n.pitch = pitch;
    n.tpc = tpc;
    n.staff = staff;
    n.attackWeight = 1.0;
    return n;
}

joint::NotationRecord recordOfNotes(std::vector<ebr::WeighedNote> notes, ebr::PedalWindowsByStaff pedals = {})
{
    joint::NotationRecord rec;
    rec.sounding.notes = std::move(notes);
    rec.sounding.pedals = std::move(pedals);
    return rec;
}

using Pitches = std::vector<int>;

// The pitches of a stretch, by pitch class from C.
Pitches pitchesIn(const joint::NotationRecord& rec, int startTick, int endTick)
{
    Pitches out;
    for (const an::ChordAnalysisTone& t : an::recordTones(rec, startTick, endTick)) {
        out.push_back(t.pitch);
    }
    return out;
}

struct Fixture {
    MasterScore* score = ScoreRW::readScore(u"data/rt_sounding.mscx");

    Fixture() = default;
    ~Fixture() { delete score; }
    Fixture(const Fixture&) = delete;
    Fixture& operator=(const Fixture&) = delete;

    static int start(int bar) { return bar == 0 ? 0 : 480 + (bar - 1) * kBar; }

    joint::NotationRecord record(const joint::AnalysisSpan& span) const
    {
        const joint::NotationRecordResult r = joint::produceNotationRecord(score, "rt_sounding", span);
        EXPECT_TRUE(r.ok) << r.error;
        return r.record;
    }

    joint::NotationRecord whole() const { return record(joint::AnalysisSpan::wholeScore()); }
    /// The bars [first, last]' own record.
    joint::NotationRecord bars(int first, int last) const
    {
        return record(joint::AnalysisSpan::ticks(start(first), start(last + 1)));
    }
};
} // namespace

TEST(RecordTonesTests, AStretchHoldsWhatSoundsInIt)
{
    // C3 held through, E4 before, G4 from the middle, B4 after
    const joint::NotationRecord rec = recordOfNotes({ note(0, 1920, 48, 14), note(0, 480, 64, 18), note(720, 960, 67, 15),
                                                      note(960, 1440, 71, 19) });
    EXPECT_EQ(pitchesIn(rec, 480, 960), (Pitches { 48, 67 }));
    EXPECT_EQ(pitchesIn(rec, 600, 700), (Pitches { 48 })) << "a held note with no attack";
    EXPECT_TRUE(an::recordTones(rec, 1920, 2400).empty());
    const std::vector<an::ChordAnalysisTone> tones = an::recordTones(rec, 480, 960);
    ASSERT_EQ(tones.size(), 2u);
    EXPECT_DOUBLE_EQ(tones[0].weight, 2.0 / 3.0);
    EXPECT_FALSE(tones[0].onsetAtRegionStart);
    EXPECT_TRUE(tones[0].isBass);
}

TEST(RecordTonesTests, APitchClassStandsAtItsLowestPitchWithThatNotesSpelling)
{
    // G#4 above Ab3
    const std::vector<an::ChordAnalysisTone> tones
        = an::recordTones(recordOfNotes({ note(0, 480, 68, mu::engraving::Tpc::TPC_G_S),
                                          note(0, 480, 56, mu::engraving::Tpc::TPC_A_B) }), 0, 480);
    ASSERT_EQ(tones.size(), 1u);
    EXPECT_EQ(tones[0].pitch, 56);
    EXPECT_EQ(tones[0].tpc, static_cast<int>(mu::engraving::Tpc::TPC_A_B));
    EXPECT_EQ(tones[0].simultaneousVoiceCount, 2);
    EXPECT_TRUE(tones[0].isBass);
}

TEST(RecordTonesTests, ANoteThatDoesNotSoundIsNoTone)
{
    ebr::WeighedNote muted = note(0, 480, 60, 14);
    muted.plays = false;
    ebr::WeighedNote hidden = note(0, 480, 62, 16);
    hidden.visible = false;
    ebr::WeighedNote grace = note(0, 480, 64, 18);
    grace.isGrace = true;
    ebr::WeighedNote drum = note(0, 480, 65, 13);
    drum.staffEligible = false;
    const joint::NotationRecord rec = recordOfNotes({ muted, hidden, grace, drum, note(0, 480, 67, 15) }, { { 0, { { 0, 1920 } } } });
    EXPECT_EQ(pitchesIn(rec, 0, 480), (Pitches { 67 }));
    EXPECT_EQ(pitchesIn(rec, 480, 960), (Pitches { 67 })) << "nor does the pedal hold it";
}

TEST(RecordTonesTests, ThePedalHoldsANoteToItsOwnEnd)
{
    // staff 0 under a pedal [240, 960), staff 1 without one
    const joint::NotationRecord rec = recordOfNotes({ note(0, 240, 48, 14), note(0, 480, 60, 14), note(0, 480, 64, 18, 1) },
                                                    { { 0, { { 240, 960 } } } });
    const std::vector<an::ChordAnalysisTone> tones = an::recordTones(rec, 480, 1920);
    ASSERT_EQ(tones.size(), 1u) << "C3 ended where the pedal began, E4 is on the other staff";
    EXPECT_EQ(tones[0].pitch, 60);
    EXPECT_EQ(tones[0].durationInRegion, 480) << "to the pedal's end";
    EXPECT_TRUE(an::recordTones(rec, 960, 1920).empty());
}

TEST(RecordTonesTests, OfTwoPedalSpansTheOneThatEndsFirstCounts)
{
    const std::vector<ebr::WeighedNote> notes { note(0, 480, 60, 14) };
    const auto tails = [&](int start, int end) {
        return ebr::pedalTails(notes, { { 0, { { 0, 960 }, { 240, 1920 } } } }, start, end, an::kDefaultChordAnalyzerPreferences);
    };
    ASSERT_EQ(tails(480, 1920).size(), 1u);
    EXPECT_EQ(tails(480, 1920)[0].duration, 480);
    // a span that is over before the stretch is none of the stretch's
    ASSERT_EQ(tails(960, 1920).size(), 1u);
    EXPECT_EQ(tails(960, 1920)[0].duration, 960);
}

TEST(RecordTonesTests, TheRecordCarriesEveryNoteOfTheNoteModel)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const nm::NoteModel model = nm::NoteModel::build(f.score);
    const joint::NotationRecord rec = f.whole();
    ASSERT_EQ(rec.sounding.notes.size(), model.notes().size());
    for (size_t i = 0; i < model.notes().size(); ++i) {
        const nm::NoteEvent& want = model.notes()[i];
        const ebr::WeighedNote& got = rec.sounding.notes[i];
        EXPECT_EQ(got.onset, want.onset);
        EXPECT_EQ(got.release, want.release);
        EXPECT_EQ(got.pitch, want.pitch);
        EXPECT_EQ(got.tpc, want.tpc);
        EXPECT_EQ(got.staff, want.staff);
    }
    ASSERT_EQ(rec.sounding.pedals.count(0), 1u);
    ASSERT_EQ(rec.sounding.pedals.at(0).size(), 1u);
    EXPECT_EQ(rec.sounding.pedals.at(0)[0].startTick, Fixture::start(2));
    EXPECT_EQ(rec.sounding.pedals.at(0)[0].endTick, Fixture::start(8));

    // an excluded staff's notes are no part of it, as they are none of the decode's input
    const joint::NotationRecordResult none
        = joint::produceNotationRecord(f.score, "rt_sounding", joint::AnalysisSpan::wholeScore(), { 0 });
    EXPECT_TRUE(none.record.sounding.notes.empty());
}

TEST(RecordTonesTests, AnUpbeatHasItsOwnNotes)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    for (const joint::NotationRecord& rec : { f.whole(), f.bars(0, 2) }) {
        EXPECT_EQ(pitchesIn(rec, 0, 480), (Pitches { 62, 55 }));
        EXPECT_EQ(pitchesIn(rec, 480, 1440), (Pitches { 48, 64 }));
    }
}

TEST(RecordTonesTests, ATiedNoteSoundsThroughAGapInItsVoice)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const int secondHalf = Fixture::start(8) + 960;
    for (const joint::NotationRecord& rec : { f.whole(), f.bars(8, 9), f.bars(9, 9) }) {
        EXPECT_EQ(pitchesIn(rec, Fixture::start(9), Fixture::start(9) + 480), (Pitches { 62, 67, 59 }));
    }
    for (const joint::NotationRecord& rec : { f.whole(), f.bars(8, 8), f.bars(8, 9) }) {
        EXPECT_EQ(pitchesIn(rec, secondHalf, Fixture::start(9)), (Pitches { 67, 59 }));
    }
}

// A passage that starts under a pedal: what was struck since the pedal's start is read for the tones, and for them alone.
TEST(RecordTonesTests, APassageUnderAPedalHearsWhatWasStruckBeforeIt)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    nm::ReadRecorder recorder;
    const joint::NotationRecord passage = f.bars(4, 5);
    const nm::ReadRecord read = recorder.take();
    const int bar4 = Fixture::start(4);
    for (const joint::NotationRecord& rec : { f.whole(), passage }) {
        EXPECT_EQ(pitchesIn(rec, bar4, bar4 + 960), (Pitches { 60, 64, 45 })) << "A2 from bar 2, C4 from bar 3";
    }
    EXPECT_EQ(*read.at(nm::ReadPlace::NoteWalk).ticks.begin(), Fixture::start(2)) << "from the pedal's start";
    EXPECT_LT(*read.at(nm::ReadPlace::NoteWalk).ticks.rbegin(), Fixture::start(7));
    // the decode's facts begin a bar before the passage, as without a pedal
    EXPECT_EQ(*read.at(nm::ReadPlace::FactNotes).ticks.begin(), Fixture::start(3));
    EXPECT_GE(*read.at(nm::ReadPlace::DecoderInput).ticks.begin(), bar4);
}

TEST(RecordTonesTests, ThePedalIsFollowedBackFourWholeNotesAtMost)
{
    const Fixture f;
    ASSERT_TRUE(f.score);
    const int bar6 = Fixture::start(6);
    ASSERT_EQ(bar6 - Fixture::start(2), ebr::kPedalTailLookBackTicks);
    for (const joint::NotationRecord& rec : { f.whole(), f.bars(6, 7) }) {
        EXPECT_EQ(pitchesIn(rec, bar6, bar6 + 480), (Pitches { 60, 64, 45 }));
        EXPECT_EQ(pitchesIn(rec, bar6 + 480, bar6 + 960), (Pitches { 60, 64 })) << "A2 is too long ago";
    }
    // a passage a bar further on, still under the pedal, does not read back to the pedal's start
    nm::ReadRecorder recorder;
    const joint::NotationRecord bar7 = f.bars(7, 7);
    EXPECT_EQ(*recorder.record().at(nm::ReadPlace::NoteWalk).ticks.begin(), Fixture::start(3));
    for (const joint::NotationRecord& rec : { f.whole(), bar7 }) {
        EXPECT_EQ(pitchesIn(rec, Fixture::start(7), Fixture::start(8)), (Pitches { 60, 62, 64, 55, 59 }));
    }
    EXPECT_EQ(pitchesIn(f.whole(), Fixture::start(8), Fixture::start(8) + 480), (Pitches { 62, 59 })) << "the pedal is over";
}
