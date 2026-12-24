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

#include "jointboundedspan.h"

#include <algorithm>
#include <utility>

#include "composing/analysis/notemodel/note_model.h"   // the read record (a test instrument)

namespace mu::composing::analysis::joint {
namespace nm = mu::composing::analysis::notemodel;
namespace {
// How many steps in a row must give the same reading.
int equalStepsNeeded(BoundedSpanStopTest test)
{
    return test == BoundedSpanStopTest::A ? 2 : 3;
}

// `rec`, the analysis of a span around the selection, cut to the ticks [a, b) of the selection (D-260).
// `selection`: the selection's own facts.
NotationRecord recordOfSelection(NotationRecord rec, const Piece& selection, int a, int b)
{
    const std::vector<int> kept = spanViewSegments(rec, a, b);
    std::vector<SegmentSlice> slices;
    for (int i : kept) {
        if (static_cast<size_t>(i) < rec.slices.size()) {
            slices.push_back(std::move(rec.slices[static_cast<size_t>(i)]));
        }
    }
    rec.segments = readingInside(rec, a, b);
    rec.slices = std::move(slices);
    rec.spanStartTick = a;
    rec.spanEndTick = b;

    // the modal reading, counted again by its one function: it reads only the ticks and keys of the segments
    DecodeResult cut;
    for (const RecordSegment& s : rec.segments) {
        SegmentSummary t;
        t.startTick = s.startTick;
        t.endTick = s.endTick;
        t.tonicPc = s.tonicPc;
        t.isMajor = s.isMajor;
        cut.segments.push_back(std::move(t));
    }
    nm::beginReadPass(nm::ReadPlace::ModalReading);
    for (const NoteRec& n : selection.notes) {
        nm::recordRead(nm::ReadPlace::ModalReading, n.onset);
    }
    rec.modalReading = computeModalReading(selection, cut, rec.sigFifths.value_or(0));
    return rec;
}
} // namespace

bool isBoundedSpanStepBars(int bars)
{
    return std::find(kBoundedSpanStepBars.begin(), kBoundedSpanStepBars.end(), bars) != kBoundedSpanStepBars.end();
}

bool isBoundedSpanLimitBars(int bars)
{
    return std::find(kBoundedSpanLimitBars.begin(), kBoundedSpanLimitBars.end(), bars) != kBoundedSpanLimitBars.end();
}

bool isBoundedSpanSettings(const BoundedSpanSettings& s)
{
    return (s.stopTest == BoundedSpanStopTest::A || s.stopTest == BoundedSpanStopTest::B)
           && (s.emptyStep == BoundedSpanEmptyStep::E1 || s.emptyStep == BoundedSpanEmptyStep::E2
               || s.emptyStep == BoundedSpanEmptyStep::E3)
           && isBoundedSpanStepBars(s.stepBars) && isBoundedSpanLimitBars(s.limitBars);
}

// The bounds as gen_window_study._measure_bounds takes them.
EventBars eventBars(const Piece& whole)
{
    EventBars b;
    bool haveReal = false;
    int realMin = 0;
    int anyMin = 0;
    nm::beginReadPass(nm::ReadPlace::BarList);
    for (size_t e = 0; e < whole.events.size(); ++e) {
        nm::recordRead(nm::ReadPlace::BarList, whole.events[e].start);
        const int bar = whole.events[e].measure;
        if (e == 0) {
            anyMin = bar;
            b.last = bar;
        } else {
            anyMin = std::min(anyMin, bar);
            b.last = std::max(b.last, bar);
            if (bar < whole.events[e - 1].measure) {
                b.monotone = false;
            }
        }
        if (bar >= 1) {
            realMin = haveReal ? std::min(realMin, bar) : bar;
            haveReal = true;
        }
        const int ei = static_cast<int>(e);
        if (b.rows.empty() || b.rows.back().bar != bar) {
            b.rows.push_back({ bar, ei, ei + 1 });
        } else {
            b.rows.back().eventHi = ei + 1;
        }
    }
    b.first = haveReal ? realMin : anyMin;
    return b;
}

// gen_window_study._event_range_for_measures, without its fallback to every event.
bool eventRangeOfBars(const Piece& whole, int barLo, int barHi, int& eventLo, int& eventHi)
{
    eventLo = -1;
    eventHi = -1;
    nm::beginReadPass(nm::ReadPlace::BarRange);
    for (int i = 0; i < static_cast<int>(whole.events.size()); ++i) {
        nm::recordRead(nm::ReadPlace::BarRange, whole.events[static_cast<size_t>(i)].start);
        const int bar = whole.events[static_cast<size_t>(i)].measure;
        if (barLo <= bar && bar <= barHi) {
            if (eventLo < 0) {
                eventLo = i;
            }
            eventHi = i + 1;
        }
    }
    if (eventLo < 0) {
        eventLo = 0;
        eventHi = 0;
        return false;
    }
    return true;
}

GrowthSpan growthSpan(const Piece& whole, const EventBars& bars, const GrowthSelection& selection, int stepBars, int step)
{
    const int n = static_cast<int>(whole.events.size());
    GrowthSpan g;
    if (step == 0) {
        g.barLo = selection.barLo;
        g.barHi = selection.barHi;
        g.eventLo = selection.eventLo;
        g.eventHi = selection.eventHi;
    } else {
        const int barLo = selection.barLo - step * stepBars;
        const int barHi = selection.barHi + step * stepBars;
        g.barLo = std::max(barLo, bars.first);
        g.barHi = std::min(barHi, bars.last);
        eventRangeOfBars(whole, g.barLo, g.barHi, g.eventLo, g.eventHi);
        if (barLo < bars.first) {
            g.eventLo = 0;
        }
        if (barHi >= bars.last) {
            g.eventHi = n;
        }
    }
    g.reachesStart = g.eventLo == 0;
    g.reachesEnd = g.eventHi == n;
    return g;
}

std::vector<RecordSegment> readingInside(const NotationRecord& rec, int startTick, int endTick)
{
    std::vector<RecordSegment> out;
    for (int i : spanViewSegments(rec, startTick, endTick)) {
        RecordSegment s = rec.segments[static_cast<size_t>(i)];
        s.startTick = std::max(s.startTick, startTick);
        s.endTick = std::min(s.endTick, endTick);
        out.push_back(std::move(s));
    }
    return out;
}

bool sameReading(const std::vector<RecordSegment>& x, const std::vector<RecordSegment>& y)
{
    return std::equal(x.begin(), x.end(), y.begin(), y.end(), [](const RecordSegment& s, const RecordSegment& t) {
        return s.startTick == t.startTick && s.endTick == t.endTick && s.tonicPc == t.tonicPc
               && s.isMajor == t.isMajor && s.classKey == t.classKey;
    });
}

void ReadingRun::add(bool empty, const std::vector<RecordSegment>& reading)
{
    m_counted = false;
    m_changed = false;
    if (empty) {
        if (m_emptyStep == BoundedSpanEmptyStep::E3 && m_any) {
            m_endedByEmptyStep = true;
        }
        if (m_emptyStep != BoundedSpanEmptyStep::E2) {
            m_equal = 0;   // the next reading has nothing to be compared with
        }
        return;
    }
    m_counted = m_equal > 0;
    m_changed = m_counted && !sameReading(reading, m_previous);
    m_equal = (m_counted && !m_changed) ? m_equal + 1 : 1;
    m_previous = reading;
    m_any = true;
}

bool ReadingRun::holds(BoundedSpanStopTest test) const
{
    return m_equal >= equalStepsNeeded(test);
}

BoundedSpanResult growBoundedSpan(const mu::engraving::Score* score, const std::string& stem, int startTick,
                                  int endTick, const BoundedSpanSettings& settings,
                                  const std::set<size_t>& excludeStaves, const SpanAnalysis& analyze,
                                  const BoundedSpanObserver& observer)
{
    BoundedSpanResult res;
    if (startTick >= endTick) {
        res.error = "empty selection: [" + std::to_string(startTick) + ", " + std::to_string(endTick) + ")";
        return res;
    }
    if (!isBoundedSpanSettings(settings)) {
        res.error = "a setting is not one of its alternatives: stop test "
                    + std::to_string(static_cast<int>(settings.stopTest)) + ", step " + std::to_string(settings.stepBars)
                    + " bars, empty step " + std::to_string(static_cast<int>(settings.emptyStep)) + ", limit "
                    + std::to_string(settings.limitBars) + " bars";
        return res;
    }

    // the selection: its events, their bars, and the part of its ticks they cover. Its facts are step 0's.
    const auto factsOf = [&](int from, int to) {
        return buildAdapterFacts(score, stem, AnalysisSpan::ticks(from, to), excludeStaves);
    };
    const AdapterFacts selection = factsOf(startTick, endTick);
    if (!selection.ok) {
        res.error = "adapter extraction failed: " + selection.error;
        return res;
    }
    if (selection.piece.events.empty()) {
        res.ok = true;   // only rests: there is nothing to analyze, and more music would not change that
        res.record.stem = selection.piece.stem;
        res.record.sigFifths = selection.sigFifths;
        res.record.declaredMode = selection.declaredMode;
        return res;
    }
    const EventRec& firstEvent = selection.piece.events.front();
    const EventRec& lastEvent = selection.piece.events.back();
    const int a = std::max(startTick, firstEvent.start);
    const int b = std::min(endTick, lastEvent.end);

    const ScoreBars bars = scoreBars(score);
    ReadingRun run(settings.emptyStep);
    NotationRecord answer;   // the last non-empty step's record
    for (int k = 0;; ++k) {
        // the step's bars, looked up outward from the selection's, and the facts of their ticks
        const int barLo = firstEvent.measure - k * settings.stepBars;
        const int barHi = lastEvent.measure + k * settings.stepBars;
        AdapterFacts widened;
        if (k > 0) {
            widened = factsOf(barLo < bars.first ? bars.startTick : barStartTick(score, barLo),
                              barHi >= bars.last ? bars.endTick : barStartTick(score, barHi + 1));
        }
        const AdapterFacts& facts = k > 0 ? widened : selection;

        NotationRecordResult r = analyze(facts);
        if (!r.ok || facts.piece.events.empty()) {
            res = BoundedSpanResult();
            res.error = r.ok ? "a wider step lost the selection's events" : r.error;   // the first cannot happen
            return res;
        }
        BoundedSpanStep step;
        step.step = k;
        step.span.barLo = k > 0 ? std::max(barLo, bars.first) : barLo;
        step.span.barHi = k > 0 ? std::min(barHi, bars.last) : barHi;
        step.span.reachesStart = facts.reachesStart;
        step.span.reachesEnd = facts.reachesEnd;
        step.events = static_cast<int>(facts.piece.events.size());
        step.spanStartTick = facts.piece.events.front().start;
        step.spanEndTick = facts.piece.events.back().end;
        step.segments = static_cast<int>(r.record.segments.size());
        step.empty = r.record.segments.empty();
        step.reading = readingInside(r.record, a, b);
        run.add(step.empty, step.reading);
        step.counted = run.counted();
        step.changed = run.changed();
        if (observer) {
            observer(step);
        }

        res.lastStep = k;
        res.span = step.span;
        if (!step.empty || k == 0) {
            answer = std::move(r.record);
        }
        if (!step.empty) {
            res.answered = true;
            res.answerStep = k;
        }

        res.stopTestHeld = run.holds(settings.stopTest) && !step.empty;
        if (run.endedByEmptyStep()) {
            res.ending = BoundedSpanEnding::EmptyStep;
            break;
        }
        if (step.span.wholeScore()) {
            res.ending = BoundedSpanEnding::WholeScore;
            break;
        }
        if (res.stopTestHeld) {
            res.ending = BoundedSpanEnding::Settled;
            break;
        }
        if ((k + 1) * settings.stepBars > settings.limitBars) {
            res.ending = BoundedSpanEnding::Limit;
            break;
        }
    }
    res.record = recordOfSelection(std::move(answer), selection.piece, a, b);
    res.ok = true;
    return res;
}

BoundedSpanResult produceBoundedNotationRecord(const mu::engraving::Score* score, const std::string& stem,
                                               int startTick, int endTick, const BoundedSpanSettings& settings,
                                               const std::set<size_t>& excludeStaves,
                                               const BoundedSpanObserver& observer)
{
    return growBoundedSpan(score, stem, startTick, endTick, settings, excludeStaves, produceSpanRecord, observer);
}
} // namespace mu::composing::analysis::joint
