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

// Layer-1 NOTE MODEL — the concert spelling on a transposing staff (OI-389).
//
// The note model pairs each note's sounding pitch (Note::ppitch(), concert) with its spelling. The
// spelling must be the concert one, Note::tpc1(): Note::tpc() is the spelling of the current display,
// which on a transposing staff is the written spelling unless Concert Pitch is on. So a score with a
// B-flat clarinet staff must give the same note model with Concert Pitch on and off, and its spellings
// must be the concert ones.

#include <gtest/gtest.h>

#include <vector>

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/instrument.h"
#include "engraving/dom/interval.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/part.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/staff.h"
#include "engraving/editing/transpose.h"
#include "engraving/style/style.h"
#include "engraving/tests/utils/scorerw.h"

#include "composing/analysis/notemodel/note_model.h"

using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;
// Aliases: mu::engraving::NoteEvent (a playback event) clashes inside `using namespace mu::engraving`.
using NEvent = mu::composing::analysis::notemodel::NoteEvent;
using NNote = mu::composing::analysis::notemodel::NotatedNote;
using mu::composing::analysis::notemodel::NoteModel;

namespace {

// The fixture data/nm_dense_start.mscx: one staff, no key signature, one 4/4 measure: the chord
// C4 E4 G4, then D4, F4, A4 — each sounding pitch once. Its concert spellings (the <tpc> the file
// stores), by pitch.
int concertTpcOf(int pitch)
{
    switch (pitch) {
    case 60: return 14;   // C
    case 62: return 16;   // D
    case 64: return 18;   // E
    case 65: return 13;   // F
    case 67: return 15;   // G
    case 69: return 17;   // A
    default: return -100; // not in the fixture
    }
}

bool sameEvent(const NEvent& a, const NEvent& b)
{
    return a.pitch == b.pitch && a.tpc == b.tpc && a.staff == b.staff && a.voice == b.voice
           && a.onset == b.onset && a.release == b.release && a.duration == b.duration
           && a.isGrace == b.isGrace && a.plays == b.plays && a.visible == b.visible
           && a.staffEligible == b.staffEligible;
}

bool sameNotated(const NNote& a, const NNote& b)
{
    return a.pitch == b.pitch && a.tpc == b.tpc && a.staff == b.staff && a.voice == b.voice
           && a.onset == b.onset && a.duration == b.duration && a.tieContinuation == b.tieContinuation
           && a.hasFermata == b.hasFermata && a.isGrace == b.isGrace && a.plays == b.plays
           && a.visible == b.visible && a.staffEligible == b.staffEligible
           && a.resolvedIndex == b.resolvedIndex;
}

} // namespace

TEST(Composing_NoteModelConcertPitchTests, TransposingStaff_SameModelConcertPitchOnAndOff)
{
    using namespace mu::engraving;
    MasterScore* score = ScoreRW::readScore(u"data/nm_dense_start.mscx");
    ASSERT_TRUE(score);
    ASSERT_FALSE(score->style().styleB(Sid::concertPitch)) << "the fixture must open at written pitch";

    // Make the staff a B-flat clarinet staff (written a major second above sounding: the
    // transposition of share/instruments/instruments.xml "bb-clarinet", diatonic -1, chromatic -2), through the DOM's own
    // transposition-change path, which writes each note's written spelling (tpc2) from its
    // concert spelling (tpc1).
    ASSERT_FALSE(score->parts().empty());
    Part* part = score->parts().front();
    Instrument* instrument = part->instrument(Fraction(0, 1));
    ASSERT_TRUE(instrument);
    const Interval oldTransposition = instrument->transpose();
    ASSERT_TRUE(oldTransposition.isZero());
    instrument->setTranspose(Interval(-1, -2));
    Transpose::transpositionChanged(score, part, oldTransposition);
    ASSERT_TRUE(part->staff(0)->transpose(Fraction(0, 1)) == Interval(-1, -2));

    // The DOM now holds both spellings: the concert ones unchanged, the written ones a major second
    // higher (so the two differ on every note; E4 is written F-sharp, tpc 20).
    int domNotes = 0;
    for (const Segment* s = score->firstMeasure()->first(SegmentType::ChordRest); s;
         s = s->next1(SegmentType::ChordRest)) {
        const ChordRest* cr = s->cr(0);
        if (!cr || !cr->isChord()) {
            continue;
        }
        for (const Note* n : toChord(cr)->notes()) {
            ++domNotes;
            EXPECT_EQ(n->tpc1(), concertTpcOf(n->ppitch())) << "pitch " << n->ppitch();
            EXPECT_NE(n->tpc2(), n->tpc1()) << "pitch " << n->ppitch();
            if (n->ppitch() == 64) {
                EXPECT_EQ(n->tpc2(), 20);
            }
        }
    }
    ASSERT_EQ(domNotes, 6);

    // Concert Pitch off (written display): the model's spellings are the concert ones.
    const NoteModel written = NoteModel::build(score);
    ASSERT_EQ(written.notes().size(), 6u);
    ASSERT_EQ(written.notatedNotes().size(), 6u);
    for (const NEvent& e : written.notes()) {
        EXPECT_EQ(e.tpc, concertTpcOf(e.pitch)) << "NoteEvent, pitch " << e.pitch;
    }
    for (const NNote& nn : written.notatedNotes()) {
        EXPECT_EQ(nn.tpc, concertTpcOf(nn.pitch)) << "NotatedNote, pitch " << nn.pitch;
    }

    // Concert Pitch on: the same model, field for field.
    score->cmdConcertPitchChanged(true);
    ASSERT_TRUE(score->style().styleB(Sid::concertPitch));
    const NoteModel concert = NoteModel::build(score);
    ASSERT_EQ(concert.notes().size(), written.notes().size());
    for (size_t i = 0; i < written.notes().size(); ++i) {
        EXPECT_TRUE(sameEvent(concert.notes()[i], written.notes()[i])) << "NoteEvent " << i;
    }
    ASSERT_EQ(concert.notatedNotes().size(), written.notatedNotes().size());
    for (size_t i = 0; i < written.notatedNotes().size(); ++i) {
        EXPECT_TRUE(sameNotated(concert.notatedNotes()[i], written.notatedNotes()[i])) << "NotatedNote " << i;
    }

    delete score;
}
