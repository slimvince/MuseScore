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

// voiceleading_tests.cpp — AXIS 2 (VOICE LEADING), the dormant foundation build.
//
// Oracle-asserted against cowork_voiceleading_axis_design.md (SIGNED 2026-07-03):
//   VL-A §5.1 — partition / losslessness / round-trip / tie inheritance / chordal
//     grouping / declared top-note reduction / profile eligibility.
//   VL-B §5.2/§0 — the four motion types + both-static drop + holds + chordal
//     reduction (hand fixtures, oracle by construction) + the §15-2 SEMITONE-EXACT
//     parallel convention; interval histogram bins + repeat/step/leap rates.

#include <gtest/gtest.h>

#include <algorithm>
#include <vector>

#include "engraving/dom/masterscore.h"
#include "engraving/tests/utils/scorerw.h"

#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/voiceleading/voicelinearview.h"
#include "composing/analysis/voiceleading/voiceleadingprofiles.h"

using namespace mu::composing::analysis::voiceleading;
using mu::composing::analysis::notemodel::NoteEvent;
using mu::composing::analysis::notemodel::NoteModel;
using mu::engraving::MasterScore;
using mu::engraving::ScoreRW;

namespace {

// Build one Layer-1 NoteEvent (the plain-data fixture primitive).
NoteEvent ne(int pitch, int staff, int voice, int onset, int release,
             int tpc = -1, bool plays = true, bool visible = true, bool staffEligible = true,
             bool isGrace = false)
{
    NoteEvent e;
    e.pitch = pitch;
    e.tpc = tpc;
    e.staff = staff;
    e.voice = voice;
    e.onset = onset;
    e.release = release;
    e.duration = release - onset;
    e.plays = plays;
    e.visible = visible;
    e.staffEligible = staffEligible;
    e.isGrace = isGrace;
    return e;
}

bool sameNote(const NoteEvent& a, const NoteEvent& b)
{
    return a.pitch == b.pitch && a.tpc == b.tpc && a.staff == b.staff && a.voice == b.voice
           && a.onset == b.onset && a.release == b.release && a.duration == b.duration
           && a.isGrace == b.isGrace && a.plays == b.plays && a.visible == b.visible
           && a.staffEligible == b.staffEligible;
}

} // namespace

// ════════════════════════════════ VL-A ════════════════════════════════════════

// §5.1 — a partition: every note in exactly one line's events exactly once; the
// round-trip (view -> notes) reproduces the L1 content in build order.
TEST(VoiceLeadingViewA, PartitionAndRoundTrip)
{
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 480), ne(64, 0, 1, 0, 480),          // two voices, staff 0
        ne(62, 0, 0, 480, 960), ne(65, 0, 1, 480, 960),
        ne(48, 1, 0, 0, 960),                                 // staff 1
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);

    // three (staff,voice) lines, sorted.
    ASSERT_EQ(view.lines.size(), 3u);
    EXPECT_EQ(view.lines[0].staff, 0); EXPECT_EQ(view.lines[0].voice, 0);
    EXPECT_EQ(view.lines[1].staff, 0); EXPECT_EQ(view.lines[1].voice, 1);
    EXPECT_EQ(view.lines[2].staff, 1); EXPECT_EQ(view.lines[2].voice, 0);

    // total member count == input count (nothing dropped/merged).
    std::size_t members = 0;
    for (const VoiceLine& l : view.lines) {
        for (const VoiceEvent& e : l.events) { members += e.notes.size(); }
    }
    EXPECT_EQ(members, notes.size());

    // round-trip: flatten reproduces the L1 CONTENT of the span (§5.1 — a partition,
    // so the multiset is preserved; the view is (staff,voice,onset)-grouped rather than
    // the model's global onset order, which is content-equivalent). Sort both by a
    // canonical key and compare element-wise.
    std::vector<NoteEvent> back = flattenToNotes(view);
    std::vector<NoteEvent> in = notes;
    ASSERT_EQ(back.size(), in.size());
    auto keyLess = [](const NoteEvent& a, const NoteEvent& b) {
        if (a.staff != b.staff) { return a.staff < b.staff; }
        if (a.voice != b.voice) { return a.voice < b.voice; }
        if (a.onset != b.onset) { return a.onset < b.onset; }
        return a.pitch < b.pitch;
    };
    std::sort(back.begin(), back.end(), keyLess);
    std::sort(in.begin(), in.end(), keyLess);
    for (std::size_t i = 0; i < in.size(); ++i) {
        EXPECT_TRUE(sameNote(back[i], in[i])) << "note " << i;
    }
}

// §5.1 — chordal voices are a recorded fact: same (staff,voice,onset) -> one chordal
// event; distinct onsets -> separate non-chordal events.
TEST(VoiceLeadingViewA, ChordalGrouping)
{
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 480), ne(64, 0, 0, 0, 480), ne(67, 0, 0, 0, 480),   // a triad chord
        ne(72, 0, 0, 480, 960),                                             // a single note
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    ASSERT_EQ(view.lines.size(), 1u);
    ASSERT_EQ(view.lines[0].events.size(), 2u);
    EXPECT_TRUE(view.lines[0].events[0].chordal);
    EXPECT_EQ(view.lines[0].events[0].notes.size(), 3u);
    EXPECT_FALSE(view.lines[0].events[1].chordal);
    EXPECT_EQ(view.lines[0].events[1].notes.size(), 1u);
}

// §5.1 — tie inheritance: L1 resolves a tied group into ONE sounding event with the
// last note's release; the view inherits that span (one event, long release).
TEST(VoiceLeadingViewA, TieResolvedSpanInherited)
{
    const std::vector<NoteEvent> notes{ ne(60, 0, 0, 0, 1920) };   // a tie-resolved whole note
    const VoiceLinearView view = buildVoiceLinearView(notes);
    ASSERT_EQ(view.lines.size(), 1u);
    ASSERT_EQ(view.lines[0].events.size(), 1u);
    EXPECT_EQ(view.lines[0].events[0].onset, 0);
    ASSERT_EQ(view.lines[0].events[0].notes.size(), 1u);
    EXPECT_EQ(view.lines[0].events[0].notes[0].release, 1920);
}

// §5.1 — declared per-query TOP-NOTE reduction; skips non-eligible members; nullopt
// when no member is profile-eligible. The lossless view keeps every member either way.
TEST(VoiceLeadingViewA, TopNoteReductionAndEligibility)
{
    // chord {60, 64, 67} all eligible -> top 67.
    {
        VoiceEvent e; e.onset = 0;
        e.notes = { {60,-1,480,480,false,true,true,true}, {64,-1,480,480,false,true,true,true},
                    {67,-1,480,480,false,true,true,true} };
        const std::optional<int> r = reducedPitch(e);
        ASSERT_TRUE(r.has_value());
        EXPECT_EQ(*r, 67);
    }
    // the top pitch is staff-INELIGIBLE -> reduction falls to the next eligible (64).
    {
        VoiceEvent e; e.onset = 0;
        VoiceNote hi; hi.pitch = 67; hi.staffEligible = false;   // ineligible top
        e.notes = { {60,-1,480,480,false,true,true,true}, {64,-1,480,480,false,true,true,true}, hi };
        EXPECT_FALSE(isProfileEligible(hi));
        const std::optional<int> r = reducedPitch(e);
        ASSERT_TRUE(r.has_value());
        EXPECT_EQ(*r, 64);
    }
    // all members ineligible -> nullopt.
    {
        VoiceEvent e; e.onset = 0;
        VoiceNote n; n.pitch = 60; n.plays = false;
        e.notes = { n };
        EXPECT_FALSE(reducedPitch(e).has_value());
    }
}

// The lossless view retains non-playing / grace / ineligible notes (nothing dropped),
// even though they are excluded from PROFILE queries.
TEST(VoiceLeadingViewA, LosslessKeepsIneligible)
{
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 480),
        ne(61, 0, 0, 0, 480, -1, /*plays*/false),                 // muted — kept, flagged
        ne(62, 0, 0, 240, 480, -1, true, true, true, /*grace*/true), // grace — kept, flagged
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    EXPECT_EQ(flattenToNotes(view).size(), 3u);
}

// ════════════════════════════════ VL-B ════════════════════════════════════════

// §0 — the four motion types + the both-static drop, oracle by construction.
TEST(VoiceLeadingProfilesB, ClassifyMotionAllTypes)
{
    MotionType m;
    // parallel — same direction, harmonic interval preserved (both +2; -4 -> -4).
    EXPECT_TRUE(classifyMotion(60, 62, 64, 66, m)); EXPECT_EQ(m, MotionType::Parallel);
    // similar — same direction, interval changes (u+4, v+1).
    EXPECT_TRUE(classifyMotion(60, 64, 64, 65, m)); EXPECT_EQ(m, MotionType::Similar);
    // contrary — opposite directions.
    EXPECT_TRUE(classifyMotion(60, 62, 64, 62, m)); EXPECT_EQ(m, MotionType::Contrary);
    // oblique — exactly one voice moves.
    EXPECT_TRUE(classifyMotion(60, 60, 64, 66, m)); EXPECT_EQ(m, MotionType::Oblique);
    // both static -> dropped (returns false, m untouched).
    EXPECT_FALSE(classifyMotion(60, 60, 64, 64, m));
}

// §15-2 — the "parallel" convention is SEMITONE-EXACT (voiceleading2._motion:
// (pu1-pv1)==(pu0-pv0)). A move both voices "up" that a GENERIC reading would call
// parallel (both up a scale step) is SIMILAR when the semitone interval changes.
TEST(VoiceLeadingProfilesB, ParallelIsSemitoneExactNotGeneric)
{
    MotionType m;
    // u: 60->61 (+1 semitone), v: 67->69 (+2 semitones). Same direction, but -7 -> -8:
    // the semitone interval changed -> SIMILAR (generic "both up" would be parallel).
    EXPECT_TRUE(classifyMotion(60, 61, 67, 69, m));
    EXPECT_EQ(m, MotionType::Similar);
    // u: 60->62, v: 67->69 (both +2, interval -7 preserved) -> PARALLEL.
    EXPECT_TRUE(classifyMotion(60, 62, 67, 69, m));
    EXPECT_EQ(m, MotionType::Parallel);
}

// §5.2 — motion profile over a two-voice view: rates, sample count, and the exposed
// per-sample motion-event series (with the two harmonic intervals).
TEST(VoiceLeadingProfilesB, MotionProfileAndEvents)
{
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 480),   ne(64, 0, 1, 0, 480),
        ne(62, 0, 0, 480, 960), ne(64, 0, 1, 480, 960),
        ne(64, 0, 0, 960, 1440), ne(66, 0, 1, 960, 1440),
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    std::vector<MotionEvent> events;
    const MotionProfile p = computeMotionProfile(view, &events);

    EXPECT_EQ(p.eligibleVoiceCount, 2);
    EXPECT_EQ(p.voicePairCount, 1);
    EXPECT_EQ(p.sampleCount, 2);          // oblique @480, parallel @960
    EXPECT_FALSE(p.defined);              // 2 < 8
    EXPECT_DOUBLE_EQ(p.oblique, 0.5);
    EXPECT_DOUBLE_EQ(p.parallel, 0.5);
    EXPECT_DOUBLE_EQ(p.similar, 0.0);
    EXPECT_DOUBLE_EQ(p.contrary, 0.0);

    ASSERT_EQ(events.size(), 2u);
    EXPECT_EQ(events[0].type, MotionType::Oblique);
    EXPECT_EQ(events[0].sampleTick, 480);
    EXPECT_EQ(events[0].harmonicIntervalBefore, 60 - 64);   // -4
    EXPECT_EQ(events[0].harmonicIntervalAfter, 62 - 64);    // -2
    EXPECT_EQ(events[1].type, MotionType::Parallel);
    EXPECT_EQ(events[1].sampleTick, 960);
    EXPECT_EQ(events[1].harmonicIntervalBefore, 62 - 64);   // -2
    EXPECT_EQ(events[1].harmonicIntervalAfter, 64 - 66);    // -2
}

// §0 — piecewise-constant HOLD: a voice with sparse onsets holds its last pitch across
// the other voice's onsets (bisect: most-recent onset <= t).
TEST(VoiceLeadingProfilesB, HoldSampling)
{
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 240),   ne(67, 0, 1, 0, 480),   // B holds 67 across A's 240/480
        ne(62, 0, 0, 240, 480),
        ne(64, 0, 0, 480, 720), ne(67, 0, 1, 480, 720),
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    const MotionProfile p = computeMotionProfile(view, nullptr);
    EXPECT_EQ(p.sampleCount, 2);          // 60->62 and 62->64 over held 67
    EXPECT_DOUBLE_EQ(p.oblique, 1.0);     // both are oblique (B static, held)
}

// §0 — a both-static sample between two moving samples is DROPPED from the count.
TEST(VoiceLeadingProfilesB, BothStaticDropped)
{
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 240),   ne(67, 0, 1, 0, 240),
        ne(60, 0, 0, 240, 480), ne(67, 0, 1, 240, 480),   // both static @240 -> dropped
        ne(64, 0, 0, 480, 720), ne(69, 0, 1, 480, 720),   // moves @480
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    const MotionProfile p = computeMotionProfile(view, nullptr);
    EXPECT_EQ(p.sampleCount, 1);          // only the @480 motion counts
    EXPECT_DOUBLE_EQ(p.similar, 1.0);     // 60->64 (+4), 67->69 (+2): -7 -> -5 changed
}

// §5.2 — a chordal voice is reduced to its TOP note for the motion profile.
TEST(VoiceLeadingProfilesB, ChordalReducedToTopNote)
{
    const std::vector<NoteEvent> notes{
        ne(48, 0, 0, 0, 480),  ne(60, 0, 0, 0, 480),      // chord {48,60} -> top 60
        ne(64, 0, 1, 0, 480),
        ne(50, 0, 0, 480, 960), ne(62, 0, 0, 480, 960),   // chord {50,62} -> top 62
        ne(64, 0, 1, 480, 960),
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    std::vector<MotionEvent> events;
    const MotionProfile p = computeMotionProfile(view, &events);
    ASSERT_EQ(events.size(), 1u);
    // top-note line A: 60->62 (+2); line B static -> oblique.
    EXPECT_EQ(events[0].type, MotionType::Oblique);
    EXPECT_EQ(events[0].harmonicIntervalBefore, 60 - 64);
}

// §5.2 — interval histogram bins + repeat/step/leap rates (== vl_profile arithmetic).
TEST(VoiceLeadingProfilesB, IntervalProfileBinsAndRates)
{
    // one voice: 60,60,62,65,60 -> |iv| = 0,2,3,5.
    const std::vector<NoteEvent> notes{
        ne(60, 0, 0, 0, 240), ne(60, 0, 0, 240, 480), ne(62, 0, 0, 480, 720),
        ne(65, 0, 0, 720, 960), ne(60, 0, 0, 960, 1200),
    };
    const VoiceLinearView view = buildVoiceLinearView(notes);
    const IntervalProfile ip = computeIntervalProfileAggregate(view);
    EXPECT_EQ(ip.intervalCount, 4);
    EXPECT_FALSE(ip.defined);                 // 4 < 8
    EXPECT_DOUBLE_EQ(ip.hist[0], 0.25);       // one |0|
    EXPECT_DOUBLE_EQ(ip.hist[2], 0.25);       // one |2|
    EXPECT_DOUBLE_EQ(ip.hist[3], 0.25);       // one |3|
    EXPECT_DOUBLE_EQ(ip.hist[5], 0.25);       // one |5|
    EXPECT_DOUBLE_EQ(ip.repeat, 0.25);        // |0|
    EXPECT_DOUBLE_EQ(ip.step, 0.25);          // |2| (1..2)
    EXPECT_DOUBLE_EQ(ip.leap, 0.50);          // |3|,|5| (>2)
}

// §5.2 — >= 8 intervals -> defined; all semitone steps -> step rate 1.0, hist[1]=1.0.
TEST(VoiceLeadingProfilesB, IntervalProfileDefinedThreshold)
{
    std::vector<NoteEvent> notes;
    for (int i = 0; i < 9; ++i) { notes.push_back(ne(60 + i, 0, 0, i * 240, (i + 1) * 240)); }
    const VoiceLinearView view = buildVoiceLinearView(notes);
    const IntervalProfile ip = computeIntervalProfileAggregate(view);
    EXPECT_EQ(ip.intervalCount, 8);
    EXPECT_TRUE(ip.defined);
    EXPECT_DOUBLE_EQ(ip.hist[1], 1.0);
    EXPECT_DOUBLE_EQ(ip.step, 1.0);
}

// A realistic chorale end-to-end: a 4-voice chorale gives >= 2 eligible voices and
// a defined motion profile (the axis runs on notated voices, §4).
TEST(VoiceLeadingProfilesB, ChoraleEndToEnd)
{
    MasterScore* score = ScoreRW::readScore(u"data/pb_chorale.mscx");
    ASSERT_NE(score, nullptr);
    const NoteModel whole = NoteModel::build(score);
    const VoiceLinearView v = buildVoiceLinearView(whole);
    const MotionProfile m = computeMotionProfile(v, nullptr);
    EXPECT_GE(m.eligibleVoiceCount, 2);
    EXPECT_GT(m.sampleCount, 0);
    delete score;
}
