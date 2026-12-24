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

// The RECORD OF A PASSAGE hears the notes sounding into it (fix plan run 11, piece P): the record of a tick range is
// the decode of the range's events with every note that sounds in them, those that began before it included. A
// passage is what an implode asks for and what a click on one note becomes (cowork_bounded_context_design.md §3.7).

#include <gtest/gtest.h>

#include <string>

#include "composing/analysis/joint/jointfactadapter.h"
#include "composing/analysis/joint/jointnotationproducer.h"

#include "engraving/dom/masterscore.h"
#include "engraving/tests/utils/scorerw.h"

namespace joint = mu::composing::analysis::joint;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;

TEST(JointPassageRecordTests, ARangesRecordHearsTheNotesSoundingIn)
{
    MasterScore* score = ScoreRW::readScore(u"data/jp_passage.mscx");
    ASSERT_TRUE(score);
    const joint::AdapterFacts whole = joint::buildAdapterFacts(score, "held");
    ASSERT_TRUE(whole.ok) << whole.error;

    // bar 1 from its second beat to its end: the C2 that began the bar still sounds
    constexpr int start = 480;
    constexpr int end = 1920;
    joint::Piece heard;
    heard.stem = whole.piece.stem;
    heard.nQuarter = whole.piece.nQuarter;
    for (const joint::EventRec& e : whole.piece.events) {
        if (e.start < end && e.end > start) {
            heard.events.push_back(e);
        }
    }
    joint::Piece begun = heard;   // without the held note
    for (const joint::NoteRec& n : whole.piece.notes) {
        if (n.onset < end && n.onset + n.dur > start) {
            heard.notes.push_back(n);
            if (n.onset >= start) {
                begun.notes.push_back(n);
            }
        }
    }
    heard.prepare();
    begun.prepare();
    ASSERT_EQ(heard.notes.size(), begun.notes.size() + 1);

    const auto scores = [&](const joint::NotationRecordResult& r) {
        EXPECT_TRUE(r.ok) << r.error;
        EXPECT_FALSE(r.record.slices.empty());
        return r.record.slices.empty() ? decltype(r.record.slices[0].chordAxis.scores)()
               : r.record.slices[0].chordAxis.scores;
    };
    const auto withHeld = scores(joint::produceNotationRecord(heard, whole.sigFifths, whole.declaredMode));
    const auto withoutHeld = scores(joint::produceNotationRecord(begun, whole.sigFifths, whole.declaredMode));
    const auto record = scores(joint::produceNotationRecord(score, "held", joint::AnalysisSpan::ticks(start, end)));
    EXPECT_NE(withHeld, withoutHeld) << "the held note must matter here, or this test shows nothing";
    EXPECT_EQ(record, withHeld);
    delete score;
}
