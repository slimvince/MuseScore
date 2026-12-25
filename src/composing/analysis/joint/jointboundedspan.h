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

#ifndef MU_COMPOSING_ANALYSIS_JOINT_JOINTBOUNDEDSPAN_H
#define MU_COMPOSING_ANALYSIS_JOINT_JOINTBOUNDEDSPAN_H

#include <array>
#include <functional>
#include <optional>
#include <set>
#include <string>
#include <vector>

#include "jointfactadapter.h"         // AdapterFacts / AnalysisSpan
#include "jointnotationproducer.h"    // NotationRecordResult (one span's analysis)
#include "jointnotationrecord.h"      // NotationRecord / RecordSegment / Piece

namespace mu::engraving {
class Score;
}

// ── The bounded span: a selection's analysis, grown until its reading settles ─────────────────────
//
// A selection is analyzed alone, then with more music on each side, until the reading INSIDE the selection
// stops changing (D-030, D-261). The added music is evidence only: the result covers the selection and nothing
// else (D-260). Every step is a fresh analysis of its whole span, never a patch of the previous one (D-264).
// A growth that ends before the reading settled, by the limit or at an empty step, is marked cut off (D-263).
//
// Each step reads its own span, never the whole score: its bars are looked up (barStartTick), its facts are those of
// its own ticks (buildAdapterFacts with the span). The span study's growth mode, tools/batch_analyze --span-study,
// cuts the same bars from the whole score's facts, because it also decodes the whole score as its reference; the
// reading inside the selection and the stop tests are shared with it.
//
// Its callers: the status bar's reading of a selected note (notationcomposingbridge.cpp) and --span-study's "product" mode.
//
// Spec: cowork_bounded_context_design.md §3 (items 5 to 10) and §4.

namespace mu::composing::analysis::joint {
// ── the four settings (D-035: every cost-driving choice is a setting) ──

/// When the reading inside the selection counts as settled. The compared reading is each segment's bounds inside
/// the selection, tonic, major or minor, and key-relative class (sameReading).
enum class BoundedSpanStopTest {
    A,   ///< equal at two steps in a row
    B    ///< equal at three steps in a row
};

/// What an EMPTY step (a span whose analysis gives no segment at all) does to the stop test.
enum class BoundedSpanEmptyStep {
    E1,   ///< the count of equal readings starts again: a step is compared only with a non-empty step just before it
    E2,   ///< the empty step is skipped: the next non-empty step is compared with the last non-empty one
    E3    ///< growth stops at the first empty step after a non-empty one, whose reading is kept and marked cut off
};

/// What a step's size counts.
enum class BoundedSpanStepUnit {
    Bars,
    SoundingSetChanges   ///< boundaries: the ticks at which a written note begins or ends (each part of a tied note too)
};

/// The music one step adds on each side: `count` bars, or all of it up to the `count`-th boundary further out. One
/// boundary is the smallest step that means anything: between two of them nothing begins or ends. The boundaries are
/// the edges of the fact adapter's events. A silence is no event but has a boundary at each edge, so a step across it
/// adds no event. A side without a further boundary takes in the rest of the score.
struct BoundedSpanStepSize {
    BoundedSpanStepUnit unit;
    int count;                        ///< at least 1
};

struct BoundedSpanSettings {
    BoundedSpanStopTest stopTest;
    int stepBars;                     ///< the stored setting, bars per step: one of kBoundedSpanStepBars
    BoundedSpanEmptyStep emptyStep;
    int limitBars;                    ///< most bars added on each side, in either unit: one of kBoundedSpanLimitBars

    /// A step of any size, stated by the request; no stored setting has it. When set, `stepBars` is not read.
    std::optional<BoundedSpanStepSize> requestStep = std::nullopt;

    BoundedSpanStepSize step() const
    {
        return requestStep.value_or(BoundedSpanStepSize { BoundedSpanStepUnit::Bars, stepBars });
    }
};

inline constexpr std::array<int, 2> kBoundedSpanStepBars { 1, 2 };
inline constexpr std::array<int, 3> kBoundedSpanLimitBars { 8, 16, 32 };

/// The four settings' values, ruled by the user on 2026-12-25 (11:58) and provisional: stop test A, steps of 1 bar,
/// empty-step rule E1, at most 16 bars added on each side. The settings' registered defaults
/// (composingconfiguration.cpp) read this constant, so a later choice is one edit here.
inline constexpr BoundedSpanSettings kPlaceholderBoundedSpanSettings {
    BoundedSpanStopTest::A, 1, BoundedSpanEmptyStep::E1, 16
};

bool isBoundedSpanStepBars(int bars);
bool isBoundedSpanLimitBars(int bars);
/// The check of a request's own step: a known unit and a count of at least 1.
bool isBoundedSpanStepSize(const BoundedSpanStepSize& step);
/// Every setting is one of its alternatives; a request's own step is checked in place of `stepBars`.
bool isBoundedSpanSettings(const BoundedSpanSettings& settings);

// ── the bars and the widening on a whole score's facts (the span study's growth and fixed-window modes) ──

/// The bars that hold events, in the fact adapter's measure numbers (0 is a pickup).
struct EventBars {
    struct Row {
        int bar = 0;
        int eventLo = 0;
        int eventHi = 0;       ///< exclusive
    };
    int first = 0;             ///< the lowest bar >= 1; the lowest bar when there is none
    int last = 0;              ///< the highest bar
    bool monotone = true;      ///< the bar numbers never decrease in event order
    std::vector<Row> rows;     ///< one per run of events in the same bar, in event order
};
EventBars eventBars(const Piece& whole);

/// The events [eventLo, eventHi) from the first to the last one whose bar lies in [barLo, barHi]. Returns false,
/// with no event, when no event does.
bool eventRangeOfBars(const Piece& whole, int barLo, int barHi, int& eventLo, int& eventHi);

/// The bars of one step's span: what is analyzed.
struct GrowthBars {
    int barLo = 0;
    int barHi = 0;             ///< inclusive
    bool reachesStart = false;
    bool reachesEnd = false;
    bool wholeScore() const { return reachesStart && reachesEnd; }
};

/// The same, with its events in the whole score's facts.
struct GrowthSpan : GrowthBars {
    int eventLo = 0;
    int eventHi = 0;           ///< exclusive
};

/// The selection's events, which lie in the bars [barLo, barHi].
struct GrowthSelection {
    int barLo = 0;
    int barHi = 0;
    int eventLo = 0;
    int eventHi = 0;
};

/// Step `step` of the growth: 0 is the selection alone; step k adds k * stepBars bars on each side. A side that
/// passes the first real bar reaches the score's start (the pickup included); one that reaches the last bar
/// reaches its end.
GrowthSpan growthSpan(const Piece& whole, const EventBars& bars, const GrowthSelection& selection, int stepBars, int step);

// ── the reading inside the selection and the stop tests ──

/// The record's segments that overlap [startTick, endTick) (spanViewSegments), their ticks cut to it.
std::vector<RecordSegment> readingInside(const NotationRecord& rec, int startTick, int endTick);

/// The comparison of the stop tests: every segment's ticks, tonic, major or minor, and class are equal.
bool sameReading(const std::vector<RecordSegment>& x, const std::vector<RecordSegment>& y);

/// The count of equal readings over the steps, under one empty-step rule.
class ReadingRun
{
public:
    explicit ReadingRun(BoundedSpanEmptyStep emptyStep)
        : m_emptyStep(emptyStep) {}

    /// Take the next step's reading. `empty`: the step's analysis gave no segment at all.
    void add(bool empty, const std::vector<RecordSegment>& reading);

    bool counted() const { return m_counted; }     ///< the last step was compared with an earlier one
    bool changed() const { return m_changed; }     ///< it was compared, and its reading differs
    bool holds(BoundedSpanStopTest test) const;    ///< the stop test holds at the last step
    bool endedByEmptyStep() const { return m_endedByEmptyStep; }   ///< E3 only

private:
    BoundedSpanEmptyStep m_emptyStep;
    std::vector<RecordSegment> m_previous;   // the reading the next one is compared with
    bool m_any = false;                      // a non-empty step was seen
    int m_equal = 0;                         // steps in a row with the same reading; 0 after an E1 or E3 empty step
    bool m_counted = false;
    bool m_changed = false;
    bool m_endedByEmptyStep = false;
};

// ── the loop ──

enum class BoundedSpanEnding {
    Settled,      ///< the stop test held before both ends of the score were reached
    WholeScore,   ///< both ends of the score were reached: there is no more music to add
    Limit,        ///< the next step would pass the limit (cut off)
    EmptyStep,    ///< an empty step ended the growth, under E3 (cut off)
    NoEvents      ///< the selection holds no note: nothing was analyzed
};

/// One step, as the observer sees it.
struct BoundedSpanStep {
    int step = 0;
    GrowthBars span;                       ///< under SoundingSetChanges, the bars of its first and last event
    int fromTick = 0;                      ///< the ticks asked for; step 0's are the selection's
    int toTick = 0;
    int events = 0;                        ///< of the span
    int spanStartTick = 0;                 ///< the first event's start
    int spanEndTick = 0;                   ///< the last event's end
    int segments = 0;                      ///< of the whole span's analysis
    bool empty = false;
    bool counted = false;                  ///< compared with an earlier step
    bool changed = false;
    std::vector<RecordSegment> reading;    ///< inside the selection
};
using BoundedSpanObserver = std::function<void (const BoundedSpanStep&)>;

/// How one step is analyzed, from the facts of its span.
using SpanAnalysis = std::function<NotationRecordResult(const AdapterFacts&)>;

struct BoundedSpanResult {
    bool ok = false;
    std::string error;         ///< set iff !ok

    /// The selection's record (D-260), valid iff ok. Its segments are the answering step's that overlap the
    /// selection, their ticks cut to it, with their posterior slices; `spanStartTick` and `spanEndTick` are the
    /// part of the selection that holds events; the modal reading is counted over the selection's notes only.
    /// A chord that began before the selection keeps the facts read from all of it (numeral, bass per event,
    /// slice): they belong to the reading, and `bassPerEvent` still begins at the chord's first event.
    NotationRecord record;

    bool answered = false;     ///< a step gave an analysis; else `record` has no segment
    BoundedSpanEnding ending = BoundedSpanEnding::NoEvents;
    bool stopTestHeld = false; ///< also possible with ending WholeScore
    int answerStep = -1;       ///< the step the record comes from: the last non-empty one
    int lastStep = -1;         ///< the last step analyzed
    GrowthBars span;           ///< the last step's span

    /// The mark of D-263: the growth was ended by a rule, not by the reading or by the score.
    bool cutOff() const { return ending == BoundedSpanEnding::Limit || ending == BoundedSpanEnding::EmptyStep; }
};

/// The loop on `score`, each step analyzed by `analyze`. The selection is the ticks [startTick, endTick), at any
/// tick (D-031); its events are those that overlap it, and its bars are the first and last event's. Step 0 is the
/// selection's events and the notes sounding in them, never widened to a barline; step k adds k times settings.step()
/// on each side: bars around the selection's bars, or boundaries outward from its events. A side that passes the first
/// real bar reaches the score's start (the pickup included); one that reaches the last bar reaches its end. The limit
/// means the same music in both units, `limitBars` bars on each side of the selection's: a step of bars that would
/// pass it is not taken; counting boundaries, each side stops at its last one inside it, and the growth ends when
/// neither side can go on. A failed step, a null score, an empty or inverted range, or a setting that is not one of
/// its alternatives give a failure, never a partial result.
BoundedSpanResult growBoundedSpan(const mu::engraving::Score* score, const std::string& stem, int startTick,
                                  int endTick, const BoundedSpanSettings& settings,
                                  const std::set<size_t>& excludeStaves, const SpanAnalysis& analyze,
                                  const BoundedSpanObserver& observer = {});

/// The product's entry: the loop on `score`, each step one span request (produceSpanRecord, so it counts in
/// notationRecordSpanProduceCount, never as a whole-score request, also when the growth reaches both ends). The
/// caller states the settings. `excludeStaves` as for produceNotationRecord.
BoundedSpanResult produceBoundedNotationRecord(const mu::engraving::Score* score, const std::string& stem,
                                               int startTick, int endTick, const BoundedSpanSettings& settings,
                                               const std::set<size_t>& excludeStaves = {},
                                               const BoundedSpanObserver& observer = {});
} // namespace mu::composing::analysis::joint

#endif // MU_COMPOSING_ANALYSIS_JOINT_JOINTBOUNDEDSPAN_H
