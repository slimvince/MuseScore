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

#pragma once

// The PASSAGE GUARD (fix plan run 11, piece P; run 13, piece G; D-030, D-031): an analysis request for a passage reads
// that passage, not the score. A notemodel::ReadRecorder records each request's reads twice: place by place (ReadPlace,
// written where the read is made) and at the reads every reader shares (SharedRead), so that a new place that walks the
// score through them is caught without being listed here. joint_passage_guard_tests.cpp's
// TheScoreIsReachedThroughTheSharedReadsOnly looks for the other ways into the score in the analysis's own files.
// SEEN ONLY BECAUSE THEY ARE LISTED (recordRead is written beside them): ties, a line's ends, the time-signature map, key
// signatures, the segments inside a measure of the marks, and the beat lookup in metricweights.cpp. NOT SEEN: the engraving
// code's own lookups (its line index) and a walk in a file that test does not scan, as the notation bridges.
//
// THE BOUND of a span, for a growth each step's own: its bars, the bar before them, and the downbeat of the bar after.
// THE EXCEPTIONS are exceptions(), below. Any other read outside the bound fails.
//
// Used by joint_passage_guard_tests.cpp and by the status bar's and chord track's tests in notation/tests.

#include <gtest/gtest.h>

#include <algorithm>
#include <functional>
#include <map>
#include <ostream>
#include <set>
#include <string>
#include <vector>

#include "composing/analysis/engravingbridge/regiontonecollector.h"   // kPedalTailLookBackTicks
#include "composing/analysis/notemodel/note_model.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/pedal.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/sig.h"
#include "engraving/dom/spanner.h"
#include "engraving/dom/tie.h"
#include "engraving/tests/utils/scorerw.h"

namespace passageguard {
namespace nm = mu::composing::analysis::notemodel;
using nm::ReadPlace;
using nm::SharedRead;

struct Fixture {
    std::string name;
    mu::engraving::MasterScore* score = nullptr;
    std::vector<const mu::engraving::Measure*> bars;
    std::vector<std::vector<int> > chains;   // the ticks of the notes of each tied chain, read from the ties themselves
    int density = 1;                         // how many times jp_passage's 6 notes the fullest bar holds, rounded up

    explicit Fixture(const char16_t* file = u"data/jp_passage.mscx")
        : name(muse::String(file).toStdString()), score(mu::engraving::ScoreRW::readScore(file))
    {
        using namespace mu::engraving;
        for (const Measure* m = score ? score->firstMeasure() : nullptr; m; m = m->nextMeasure()) {
            bars.push_back(m);
            int notes = 0;
            for (const Segment* s = m->first(SegmentType::ChordRest); s; s = s->next(SegmentType::ChordRest)) {
                for (track_idx_t track = 0; track < score->ntracks(); ++track) {
                    const ChordRest* cr = s->cr(track);
                    if (!cr || !cr->isChord()) {
                        continue;
                    }
                    notes += static_cast<int>(toChord(cr)->notes().size());
                    for (const Note* n : toChord(cr)->notes()) {
                        if (n->tieBack() || !n->tieFor()) {
                            continue;
                        }
                        std::vector<int> chain { n->tick().ticks() };
                        while (n->tieFor() && n->tieFor()->endNote()) {
                            n = n->tieFor()->endNote();
                            chain.push_back(n->tick().ticks());
                        }
                        chains.push_back(chain);
                    }
                }
            }
            density = std::max(density, (notes + 5) / 6);
        }
    }

    ~Fixture() { delete score; }
    Fixture(const Fixture&) = delete;
    Fixture& operator=(const Fixture&) = delete;

    /// The start tick of bar `number`, counted from 1; one past the last bar gives the score's end.
    int start(int number) const
    {
        return number > static_cast<int>(bars.size()) ? score->endTick().ticks()
               : bars[static_cast<size_t>(number - 1)]->tick().ticks();
    }

    /// The bar number a touched tick lies in.
    int barAt(int tick) const
    {
        int n = 1;
        while (n < static_cast<int>(bars.size()) && start(n + 1) <= tick) {
            ++n;
        }
        return n;
    }

    std::set<int> barsOf(const std::set<int>& ticks) const
    {
        std::set<int> out;
        for (int t : ticks) {
            out.insert(barAt(t));
        }
        return out;
    }
};

// The entries one bar can hold at a place, where that is limited; Fixture::density times as many in a fuller score.
// jp_passage has at most 4 segments, 4 events and 6 notes that begin in a bar. An event search may read an event
// twice, the decoder gets events and notes, and the grid is asked once per note and up to 4 times per bar.
inline int mostPerBar(ReadPlace place)
{
    switch (place) {
    case ReadPlace::MeterWalk: case ReadPlace::BarMap: case ReadPlace::MeterFields: case ReadPlace::MarkWalk: return 1;
    case ReadPlace::NoteWalk: case ReadPlace::EventLattice: case ReadPlace::BarList: case ReadPlace::BarRange: return 4;
    case ReadPlace::FactNotes: case ReadPlace::ModalReading: return 6;
    case ReadPlace::SpanCut: case ReadPlace::GrowthSelection: return 8;
    case ReadPlace::GridFill: case ReadPlace::DecoderInput: return 10;
    default: return 0;   // no limit
    }
}

// The ticks a request for a span may read: from the start of the bar before it to the downbeat of the bar after it.
struct Bound {
    int first = 0;
    int last = 0;        // inclusive
    int pedalFrom = 0;   // where a sustain pedal allows the notes to be read from; `first` without one
    bool holds(int tick) const { return first <= tick && tick <= last; }
    bool underPedal(int tick) const { return pedalFrom <= tick && tick < first; }
};

inline Bound boundOf(const Fixture& f, int barLo, int barHi)
{
    Bound b;
    b.first = f.start(std::max(1, barLo - 1));
    b.last = f.start(barHi + 1);
    // The earliest start of a sustain pedal that sounds into the span's first bar, 4 whole notes before that bar at
    // most. Notes are read by whole bars, so it is the start of the bar that holds that tick.
    const int spanFirst = f.start(barLo);
    int from = spanFirst;
    for (const auto& entry : f.score->spanner()) {
        const mu::engraving::Spanner* s = entry.second;
        if (!s->isPedal() || s->tick().ticks() >= spanFirst || s->tick2().ticks() <= spanFirst) {
            continue;
        }
        const muse::String& text = toPedal(s)->beginText();
        if (text != u"<sym>keyboardPedalSost</sym>" && text != u"<sym>keyboardPedalS</sym>") {
            from = std::min(from, s->tick().ticks());
        }
    }
    from = std::max(from, spanFirst - mu::composing::analysis::engravingbridge::kPedalTailLookBackTicks);
    b.pedalFrom = std::min(b.first, f.start(f.barAt(from)));
    return b;
}

// Whether `chain` has a note that a walk of the bound reads.
inline bool sounds(const std::vector<int>& chain, const Bound& b)
{
    return std::any_of(chain.begin(), chain.end(), [&](int t) { return b.holds(t) || b.underPedal(t); });
}

inline bool inASoundingChain(const Fixture& f, const Bound& b, int tick)
{
    return std::any_of(f.chains.begin(), f.chains.end(), [&](const std::vector<int>& chain) {
        return std::count(chain.begin(), chain.end(), tick) && sounds(chain, b);
    });
}

// A read allowed outside the bound. A new one is one row here.
struct Exception {
    const char* name;
    SharedRead kind;
    std::function<bool(const Fixture&, const Bound&, int tick)> allows;
};

inline const char* const kTieBack = "a tied chain followed back from a note in the bound";
inline const char* const kMeterChange = "an entry of the time-signature map";
inline const char* const kScoreEnds = "the score's first or last bar";
inline const char* const kTieAhead = "a tied chain followed ahead from a note in the bound";
inline const char* const kLineEnd = "the end stored in a line that overlaps the bound";
inline const char* const kPedalBack = "the bars back to the start of a sustain pedal that sounds in";
inline const char* const kSoundingOnset = "the beat of a note that sounds in by a tie or a pedal";

inline const std::vector<Exception>& exceptions()
{
    static const std::vector<Exception> list {
        { kTieBack, SharedRead::TieBack,
          [](const Fixture& f, const Bound& b, int tick) { return tick < b.first && inASoundingChain(f, b, tick); } },
        { kMeterChange, SharedRead::MeterChange,
          [](const Fixture& f, const Bound&, int tick) { return f.score->sigmap()->count(tick) == 1; } },
        { kScoreEnds, SharedRead::Lookup,
          [](const Fixture& f, const Bound&, int tick) {
              return tick == f.start(1) || tick == f.start(static_cast<int>(f.bars.size()));
          } },
        { kTieAhead, SharedRead::TieAhead,   // and never more notes than the chains have (readsOutside)
          [](const Fixture& f, const Bound& b, int tick) { return tick > b.last && inASoundingChain(f, b, tick); } },
        { kLineEnd, SharedRead::LineEnd,
          [](const Fixture& f, const Bound& b, int tick) {
              const auto& lines = f.score->spanner();
              return std::any_of(lines.begin(), lines.end(), [&](const auto& entry) {
                  const int from = entry.second->tick().ticks();
                  const int to = entry.second->tick2().ticks();
                  return entry.second->isTextLineBase() && (tick == from || tick == to) && from <= b.last && to >= b.first;
              });
          } },
        { kPedalBack, SharedRead::PedalBack, [](const Fixture&, const Bound& b, int tick) { return b.underPedal(tick); } },
        { kSoundingOnset, SharedRead::SoundingOnset,
          [](const Fixture& f, const Bound& b, int tick) {
              return b.underPedal(tick) || (tick < b.first && inASoundingChain(f, b, tick));
          } },
    };
    return list;
}

// What one exception was used for: the bars read, and how many ticks, or notes or lines where the read names them.
struct Excepted {
    std::set<int> bars;
    int count = 0;
    bool operator==(const Excepted& o) const { return bars == o.bars && count == o.count; }
};

inline void PrintTo(const Excepted& e, std::ostream* os)
{
    *os << e.count << " in bars";
    for (int bar : e.bars) {
        *os << " " << bar;
    }
}

using ExceptedReads = std::map<std::string, Excepted>;

// The reads outside the bound of the bars [lo, hi]: those no exception allows, in words, and the others.
struct Outside {
    std::vector<std::string> refused;
    ExceptedReads excepted;
};

inline Outside readsOutside(const Fixture& f, const nm::ReadRecord& rec, int lo, int hi)
{
    const Bound bound = boundOf(f, lo, hi);
    Outside out;
    const auto where = [&](int tick) {
        return " in bar " + std::to_string(f.barAt(tick)) + " (tick " + std::to_string(tick) + ")";
    };
    for (int i = 0; i < static_cast<int>(SharedRead::Count); ++i) {
        const SharedRead kind = static_cast<SharedRead>(i);
        const nm::ReadRecord::Place& read = rec.at(kind);
        const auto e = std::find_if(exceptions().begin(), exceptions().end(), [&](const Exception& x) { return x.kind == kind; });
        for (int tick : read.ticks) {
            if (bound.holds(tick)) {
                continue;
            }
            if (e != exceptions().end() && e->allows(f, bound, tick)) {
                Excepted& x = out.excepted[e->name];
                x.bars.insert(f.barAt(tick));
                ++x.count;
            } else {
                out.refused.push_back(nm::sharedReadName(kind) + where(tick));
            }
        }
        if (!read.items.empty() && e != exceptions().end() && out.excepted.count(e->name)) {
            out.excepted[e->name].count = static_cast<int>(std::count_if(read.items.begin(), read.items.end(), [&](const auto& item) {
                return kind == SharedRead::LineEnd || !bound.holds(item.second);
            }));
        }
    }

    // the notes read ahead: no more than the tied chains that sound in the bound have after it
    const auto after = [&](int tick) { return tick > bound.last; };
    long chained = 0;
    for (const std::vector<int>& chain : f.chains) {
        chained += sounds(chain, bound) ? std::count_if(chain.begin(), chain.end(), after) : 0;
    }
    const auto& ahead = rec.at(SharedRead::TieAhead).items;
    const long read = std::count_if(ahead.begin(), ahead.end(), [&](const auto& item) { return after(item.second); });
    if (read > chained) {
        out.refused.push_back(std::to_string(read) + " notes read ahead, the tied chains account for " + std::to_string(chained));
    }

    for (int i = 0; i < static_cast<int>(ReadPlace::Count); ++i) {
        const ReadPlace place = static_cast<ReadPlace>(i);
        if (place == ReadPlace::PointLookup || place == ReadPlace::TiedChain) {
            continue;   // judged above, by the measure found and by the direction of the tie
        }
        for (int tick : rec.at(place).ticks) {
            if (!bound.holds(tick) && !(place == ReadPlace::NoteWalk && bound.underPedal(tick))) {
                out.refused.push_back("place '" + std::string(nm::readPlaceName(place)) + "'" + where(tick));
            }
        }
    }
    return out;
}

// No read outside the bound of the bars [lo, hi] but the exceptions, and at each place no more entries than those bars
// hold. The exceptions used are returned.
inline ExceptedReads expectInside(const Fixture& f, const nm::ReadRecord& rec, int lo, int hi, const std::string& ctx)
{
    const Outside out = readsOutside(f, rec, lo, hi);
    for (const std::string& r : out.refused) {
        ADD_FAILURE() << ctx << ": " << r << ", outside bars " << std::max(1, lo - 1) << " to " << hi
                      << " and the next downbeat";
    }
    const int first = std::max(1, lo - 1);
    const int bars = std::min(static_cast<int>(f.bars.size()), hi + 1) - first + 1;
    const int pedalBars = first - f.barAt(boundOf(f, lo, hi).pedalFrom);
    for (int i = 0; i < static_cast<int>(ReadPlace::Count); ++i) {
        const ReadPlace place = static_cast<ReadPlace>(i);
        if (mostPerBar(place) > 0) {
            EXPECT_LE(static_cast<int>(rec.at(place).largestPass),
                      mostPerBar(place) * f.density * (bars + (place == ReadPlace::NoteWalk ? pedalBars : 0)))
                << ctx << ": place '" << nm::readPlaceName(place) << "', entries read or made in one pass";
        }
    }
    for (const auto& used : out.excepted) {   // listed in the test program's XML report
        ::testing::Test::RecordProperty(ctx + ": " + used.first, ::testing::PrintToString(used.second));
    }
    return out.excepted;
}

inline nm::ReadRecord recordOf(const std::function<void()>& request)
{
    nm::ReadRecorder recorder;
    request();
    return recorder.take();
}

// The same reads at every place and of every shared kind.
inline void expectSameReads(const nm::ReadRecord& a, const nm::ReadRecord& b, const std::string& ctx)
{
    for (int i = 0; i < static_cast<int>(ReadPlace::Count); ++i) {
        const ReadPlace place = static_cast<ReadPlace>(i);
        EXPECT_EQ(a.at(place).ticks, b.at(place).ticks) << ctx << ": " << nm::readPlaceName(place);
        EXPECT_EQ(a.at(place).entries, b.at(place).entries) << ctx << ": " << nm::readPlaceName(place);
    }
    for (int i = 0; i < static_cast<int>(SharedRead::Count); ++i) {
        const SharedRead kind = static_cast<SharedRead>(i);
        EXPECT_EQ(a.at(kind).ticks, b.at(kind).ticks) << ctx << ": " << nm::sharedReadName(kind);
        EXPECT_EQ(a.at(kind).entries, b.at(kind).entries) << ctx << ": " << nm::sharedReadName(kind);
    }
}
} // namespace passageguard
