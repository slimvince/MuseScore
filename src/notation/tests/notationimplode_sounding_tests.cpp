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

// What the chord track writes ("as written") where a note sounds though no written note of the stretch says so, and in
// an upbeat. The music, and the notes each stretch holds, are described in composing/tests/record_tones_tests.cpp.

#include <gtest/gtest.h>

#include <set>

#include "global/types/translatablestring.h"
#include "test_helpers.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"
#include "engraving/tests/utils/scorerw.h"

#include "composing/analysis/notemodel/note_model.h"

#include "notation/internal/notationimplodebridge.h"

using namespace mu::engraving;

namespace {
constexpr staff_idx_t kTreble = 1;

// The pitches written on the two chord-track staves in the chord that covers `tick`.
std::set<int> writtenAt(const MasterScore* score, int tick)
{
    std::set<int> pitches;
    for (staff_idx_t staff : { kTreble, kTreble + 1 }) {
        for (const Segment* s = score->firstSegment(SegmentType::ChordRest); s && s->tick().ticks() <= tick;
             s = s->next1(SegmentType::ChordRest)) {
            const ChordRest* cr = s->cr(staff * VOICES);
            if (cr && cr->isChord() && tick < (cr->tick() + cr->actualTicks()).ticks()) {
                for (const Note* n : toChord(cr)->notes()) {
                    pitches.insert(n->pitch());
                }
            }
        }
    }
    return pitches;
}

// The present analysis for one test; the setting as it was afterwards.
class PresentAnalysis
{
public:
    PresentAnalysis()
        : m_before(analysisConfig()->useJointNotationRecord()) { analysisConfig()->setUseJointNotationRecord(true); }
    ~PresentAnalysis() { analysisConfig()->setUseJointNotationRecord(m_before); }
    PresentAnalysis(const PresentAnalysis&) = delete;
    PresentAnalysis& operator=(const PresentAnalysis&) = delete;

private:
    bool m_before;
};
} // namespace

TEST(Notation_ImplodeSoundingTests, TheChordTrackWritesWhatSounds)
{
    ASSERT_TRUE(analysisConfig());
    const PresentAnalysis presentAnalysis;
    MasterScore* score = ScoreRW::readScore(u"../../../composing/tests/data/rt_sounding.mscx");
    ASSERT_TRUE(score);
    score->startCmd(muse::TranslatableString::untranslatable("Chord track tests"));
    EXPECT_TRUE(mu::notation::populateChordTrack(score, Fraction(0, 1), score->endTick(), kTreble,
                                                 /*useCollectedTones=*/ true));
    score->endCmd();

    // one chord with the start of bar 1, whose own notes are C3 and E4
    EXPECT_EQ(writtenAt(score, 0), (std::set<int> { 48, 55, 62, 64 })) << "the upbeat's G3 and D4 too";
    EXPECT_EQ(writtenAt(score, 8160).count(45), 1u) << "A2, struck three bars before, held by the pedal";
    EXPECT_EQ(writtenAt(score, 14880).count(59), 1u) << "B3, tied over a gap in its voice";
    delete score;
}

// The command still asks for the whole score's record (fix plan step 2). The chords and tones it writes for its bars are
// made from the notes of that record, so the score's notes and marks are read once, by that one request.
TEST(Notation_ImplodeSoundingTests, TheChordTrackReadsTheNotesOnce)
{
    namespace nm = mu::composing::analysis::notemodel;
    ASSERT_TRUE(analysisConfig());
    const PresentAnalysis presentAnalysis;
    for (bool collected : { false, true }) {
        MasterScore* score = ScoreRW::readScore(u"../../../composing/tests/data/rt_sounding.mscx");
        ASSERT_TRUE(score);
        score->startCmd(muse::TranslatableString::untranslatable("Chord track tests"));
        nm::ReadRecorder recorder;
        EXPECT_TRUE(mu::notation::populateChordTrack(score, Fraction::fromTicks(6240), Fraction::fromTicks(10080), kTreble,
                                                     collected));
        const nm::ReadRecord read = recorder.take();
        score->endCmd();
        for (nm::ReadPlace place : { nm::ReadPlace::NoteWalk, nm::ReadPlace::MarkWalk }) {
            EXPECT_GT(read.at(place).entries, 0u) << nm::readPlaceName(place);
            EXPECT_EQ(read.at(place).entries, read.at(place).largestPass) << nm::readPlaceName(place);
        }
        delete score;
    }
}
