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

// ── The staff rule and the metric weight of a beat ────────────────────────────
//
// Each test asserts the *contract / music-theory correct* value, re-derived at
// source — never an echo of the implementation's current output.

#include <gtest/gtest.h>

#include "engraving/dom/instrument.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/part.h"
#include "engraving/dom/sig.h"
#include "engraving/dom/staff.h"
#include "engraving/types/fraction.h"
#include "engraving/types/types.h"
#include "engraving/tests/utils/scorerw.h"

#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/engravingbridge/regiontonecollector.h"
#include "composing/analysis/scoreharvest/metricweights.h"

using mu::engraving::BeatType;
using mu::engraving::Fraction;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;
using mu::engraving::TimeSigFrac;

using mu::composing::analysis::notemodel::NoteModel;
using NEvent = mu::composing::analysis::notemodel::NoteEvent;

namespace ebr = mu::composing::analysis::engravingbridge;
namespace shv = mu::composing::analysis::scoreharvest;

namespace {

// staffEligible flag of the first note on a staff, as computed by the instrumented
// production path NoteModel::build (which calls ebr::staffIsEligible). -1 = no note.
int builtStaffEligible(const NoteModel& model, int staff)
{
    for (const NEvent& e : model.notes()) {
        if (e.staff == staff) {
            return e.staffEligible ? 1 : 0;
        }
    }
    return -1;
}

} // namespace

// ─────────────────────────────────────────────────────────────────────────────
// regiontonecollector.h — staffIsEligible / isChordTrackStaff predicates
// ─────────────────────────────────────────────────────────────────────────────

// Oracle: a staff is INELIGIBLE for harmonic analysis when it is a chord-track
// staff (marked via either the part/instrument long name OR the track name), a
// hidden staff, or a percussion (drumset) staff; an ordinary visible pitched staff
// is eligible. Each case is asserted both directly (the predicate unit) AND through
// the production path NoteModel::build, which calls the same staffIsEligible and
// flags every NoteEvent — the path the live pipeline actually uses.
TEST(Composing_EngravingBridgeBranchTests, EB_StaffPredicates_OrdinaryHiddenDrumsetChordTrack)
{
    const Fraction t0 = Fraction(0, 1);

    // (a) Ordinary pitched staff: not chord-track, eligible (positive control).
    {
        MasterScore* sc = ScoreRW::readScore(u"data/nm_two_staff.mscx");
        ASSERT_TRUE(sc);
        EXPECT_FALSE(ebr::isChordTrackStaff(sc, 0)) << "ordinary Piano staff is not a chord track";
        EXPECT_TRUE(ebr::staffIsEligible(sc, 0, t0)) << "ordinary visible pitched staff is eligible";
        EXPECT_EQ(builtStaffEligible(NoteModel::build(sc), 0), 1) << "ordinary staff flagged eligible";
        delete sc;
    }

    // (b) Hidden staff: Part::show() == false -> Staff::show() == false -> ineligible.
    {
        MasterScore* sc = ScoreRW::readScore(u"data/nm_two_staff.mscx");
        ASSERT_TRUE(sc);
        ASSERT_TRUE(ebr::staffIsEligible(sc, 0, t0));
        sc->staff(0)->part()->setShow(false);
        EXPECT_FALSE(ebr::staffIsEligible(sc, 0, t0)) << "a hidden staff must be ineligible";
        EXPECT_EQ(builtStaffEligible(NoteModel::build(sc), 0), 0) << "hidden staff flagged ineligible";
        delete sc;
    }

    // (c) Drumset (percussion) staff: useDrumset() == true -> ineligible.
    {
        MasterScore* sc = ScoreRW::readScore(u"data/nm_two_staff.mscx");
        ASSERT_TRUE(sc);
        ASSERT_TRUE(ebr::staffIsEligible(sc, 0, t0));
        sc->staff(0)->part()->instrument(t0)->setUseDrumset(true);
        EXPECT_FALSE(ebr::staffIsEligible(sc, 0, t0)) << "a drumset staff must be ineligible";
        EXPECT_EQ(builtStaffEligible(NoteModel::build(sc), 0), 0) << "drumset staff flagged ineligible";
        delete sc;
    }

    // (d) Chord-track staff marked via the TRACK name (nm_staff_eligibility):
    //     ineligible; the ordinary staff in the same score stays eligible.
    {
        MasterScore* sc = ScoreRW::readScore(u"data/nm_staff_eligibility.mscx");
        ASSERT_TRUE(sc);
        EXPECT_FALSE(ebr::isChordTrackStaff(sc, 0)) << "staff 0 (Piano) is not a chord track";
        EXPECT_TRUE(ebr::staffIsEligible(sc, 0, t0));
        EXPECT_TRUE(ebr::isChordTrackStaff(sc, 1)) << "staff 1 is a chord track";
        EXPECT_FALSE(ebr::staffIsEligible(sc, 1, t0)) << "a chord-track staff must be ineligible";
        const NoteModel m = NoteModel::build(sc);
        EXPECT_EQ(builtStaffEligible(m, 0), 1);
        EXPECT_EQ(builtStaffEligible(m, 1), 0) << "chord-track staff flagged ineligible";
        delete sc;
    }

    // (e) Chord-track staff marked via the part/instrument LONG name (eb_steps,
    //     staff 0 long name "Chord Track") -> the partName() arm of isChordTrackStaff.
    {
        MasterScore* sc = ScoreRW::readScore(u"data/eb_steps.mscx");
        ASSERT_TRUE(sc);
        EXPECT_TRUE(ebr::isChordTrackStaff(sc, 0)) << "staff 0 long name marks it a chord track";
        EXPECT_FALSE(ebr::staffIsEligible(sc, 0, t0));
        EXPECT_EQ(builtStaffEligible(NoteModel::build(sc), 0), 0)
            << "long-name chord-track staff flagged ineligible";
        delete sc;
    }
}

// ─────────────────────────────────────────────────────────────────────────────
// scoreharvest/metricweights.cpp
// ─────────────────────────────────────────────────────────────────────────────

// Oracle: the third beat of a 12/8 (compound quadruple) bar is COMPOUND_STRESSED (6/8 has only two beats, so
// its second beat is unstressed), and weighs 0.85 like the simple-stressed beat, against the down-beat's 1.0.
TEST(Composing_EngravingBridgeBranchTests, EB_MetricWeights_CompoundStressedDirect)
{
    ASSERT_EQ(TimeSigFrac(12, 8).rtick2beatType(1440), BeatType::COMPOUND_STRESSED);

    EXPECT_DOUBLE_EQ(shv::regionMetricWeightForBeatType(BeatType::COMPOUND_STRESSED), 0.85);
    EXPECT_DOUBLE_EQ(shv::regionMetricWeightForBeatType(BeatType::SIMPLE_STRESSED), 0.85);
    EXPECT_DOUBLE_EQ(shv::regionMetricWeightForBeatType(BeatType::DOWNBEAT), 1.0);
}
