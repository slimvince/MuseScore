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

#include "notatedmarks.h"

#include <algorithm>
#include <cctype>
#include <set>
#include <tuple>

#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/slicing/slicer.h"

#include "engraving/dom/barline.h"
#include "engraving/dom/breath.h"
#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/gradualtempochange.h"
#include "engraving/dom/keysig.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/pedal.h"
#include "engraving/dom/score.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/spanner.h"
#include "engraving/dom/spannermap.h"
#include "engraving/dom/staff.h"
#include "engraving/dom/textbase.h"
#include "engraving/dom/textlinebase.h"

namespace mu::composing::analysis::notemodel {

using namespace mu::engraving;

namespace {

auto fields(const NotatedMark& m)
{
    return std::tie(m.tick, m.kind, m.staff, m.voice, m.endTick, m.visible, m.attachment, m.barLineType, m.repeatCount,
                    m.drawnByLayout, m.tempoChange, m.recognizedByWords, m.text, m.pedal);
}

struct TempoWords {
    bool found = false;
    GradualTempoChangeType change = GradualTempoChangeType::Undefined;
};

// Whether a plain text speaks of the tempo, by its words. Most scores hold "ritard." as staff text, not as a tempo
// element, so the text is the only trace of it. The words are the Italian names MuseScore's own tempo lines have
// (GradualTempoChangeType) with their usual abbreviations, and "tempo" and "mosso" ("a tempo", "meno mosso"). Left out:
// "sostenuto", mostly a manner of playing, and other languages ("zurückhaltend", "cédez"). The list is a choice, not
// measured. A word for a change of tempo directly after "senza" (without) or "non" (not) says that there is none, and is
// passed over ("senza rallentare", "a tempo (senza rit.)"; in all such texts of the corpora the two stand together).
TempoWords tempoWords(const std::string& text)
{
    struct Word {
        const char* letters;
        bool beginning;   // a longer word that begins so counts too
        GradualTempoChangeType change;
    };
    static const std::vector<Word> words {
        { "rit", false, GradualTempoChangeType::Ritardando }, { "ritard", true, GradualTempoChangeType::Ritardando },
        { "riten", true, GradualTempoChangeType::Ritardando }, { "rall", true, GradualTempoChangeType::Rallentando },
        { "allarg", true, GradualTempoChangeType::Allargando }, { "lentando", false, GradualTempoChangeType::Lentando },
        { "slentando", false, GradualTempoChangeType::Lentando }, { "calando", false, GradualTempoChangeType::Calando },
        { "morendo", false, GradualTempoChangeType::Morendo }, { "smorz", true, GradualTempoChangeType::Smorzando },
        { "accel", true, GradualTempoChangeType::Accelerando }, { "stringendo", false, GradualTempoChangeType::Stringendo },
        { "precipitando", false, GradualTempoChangeType::Precipitando },
        { "tempo", false, GradualTempoChangeType::Undefined }, { "mosso", false, GradualTempoChangeType::Undefined },
    };

    TempoWords out;
    std::string token;
    bool denied = false;   // the word before was "senza" or "non"
    for (std::size_t i = 0; i <= text.size(); ++i) {
        const unsigned char c = i < text.size() ? static_cast<unsigned char>(text[i]) : ' ';
        if (c >= 0x80 || std::isalpha(c)) {
            token += static_cast<char>(std::tolower(c));
            continue;
        }
        if (token.empty()) {
            continue;
        }
        for (const Word& w : words) {
            if (denied && w.change != GradualTempoChangeType::Undefined) {
                continue;
            }
            if (w.beginning ? token.rfind(w.letters, 0) == 0 : token == w.letters) {
                out.found = true;
                if (w.change != GradualTempoChangeType::Undefined) {
                    out.change = w.change;   // the first word that names a slowing or quickening
                    return out;
                }
            }
        }
        denied = token == "senza" || token == "non";
        token.clear();
    }
    return out;
}

// The words of a line's begin text, without its formatting tags.
std::string withoutTags(const std::string& xml)
{
    std::string out;
    bool inTag = false;
    for (char c : xml) {
        if (c == '<' || c == '>') {
            inTag = c == '<';
        } else if (!inTag) {
            out += c;
        }
    }
    return out;
}

class Reader
{
public:
    Reader(const Score* score, int start, int end)
        : m_score(score), m_start(start), m_end(end) {}

    std::vector<NotatedMark> read()
    {
        const Measure* first = measureAt(m_score, m_start);
        recordRead(ReadPlace::PointLookup, m_start);
        beginReadPass(ReadPlace::MarkWalk);
        for (const Measure* m = first; m && m->tick().ticks() < m_end; m = measureAfter(m, m_end)) {
            recordRead(ReadPlace::MarkWalk, m->tick().ticks());
            readMeasure(m);
        }
        readLines();

        std::sort(m_marks.begin(), m_marks.end(),
                  [](const NotatedMark& a, const NotatedMark& b) { return fields(a) < fields(b); });
        // A mark of the whole texture can be there once per staff (a tempo text's copies): it is one mark.
        m_marks.erase(std::unique(m_marks.begin(), m_marks.end(), [](const NotatedMark& a, const NotatedMark& b) {
            return a.staff < 0 && a == b;
        }), m_marks.end());
        return std::move(m_marks);
    }

private:
    bool opensInRange(int tick) const { return m_start <= tick && tick < m_end; }
    bool closesInRange(int tick) const { return m_start < tick && tick <= m_end; }

    static NotatedMark markAt(NotatedMarkKind kind, int tick, const EngravingItem* item)
    {
        NotatedMark mark;
        mark.kind = kind;
        mark.tick = tick;
        mark.endTick = tick;
        mark.staff = item->systemFlag() ? -1 : static_cast<int>(item->staffIdx());
        mark.visible = item->visible();
        return mark;
    }

    void readMeasure(const Measure* m)
    {
        const int measureTick = m->tick().ticks();
        const int measureEnd = m->endTick().ticks();
        for (const Segment* s = m->first(); s; s = s->next()) {
            const int tick = s->tick().ticks();
            recordRead(SharedRead::Segment, tick);
            // What is written at a measure's start belongs to it, whatever it is; so does what is written at its end
            // (a text after the last note), which the next measure's segments do not hold.
            const bool closes = tick > measureTick
                                && (tick == measureEnd || s->isType(SegmentType::BarLineType | SegmentType::Breath));
            const bool inRange = closes ? closesInRange(tick) : opensInRange(tick);
            if (s->isType(SegmentType::BarLineType)) {
                readBarLines(s, m, inRange);
            }
            if (!inRange) {
                continue;
            }
            readAnnotations(s);
            if (s->isBreathType()) {
                for (const EngravingItem* e : s->elist()) {
                    if (e && e->isBreath()) {
                        NotatedMark mark = markAt(toBreath(e)->isCaesura() ? NotatedMarkKind::Caesura
                                                  : NotatedMarkKind::BreathMark, tick, e);
                        mark.voice = static_cast<int>(e->voice());
                        m_marks.push_back(mark);
                    }
                }
            } else if (s->isKeySigType()) {
                readKeySignatures(s);
            }
        }
        // the repeats at a measure's ends are flags of the measure; layout makes their bar lines from them
        const auto drawn = [&](BarLineType type, int tick) {
            return std::any_of(m_marks.begin(), m_marks.end(), [&](const NotatedMark& mark) {
                return mark.kind == NotatedMarkKind::BarLine && mark.barLineType == type && mark.tick == tick;
            });
        };
        if (m->repeatStart() && opensInRange(measureTick) && !drawn(BarLineType::START_REPEAT, measureTick)) {
            addBarLine(BarLineType::START_REPEAT, measureTick, -1, true);
        }
        if (m->repeatEnd() && closesInRange(measureEnd) && !drawn(BarLineType::END_REPEAT, measureEnd)) {
            addBarLine(BarLineType::END_REPEAT, measureEnd, -1, true).repeatCount = m->repeatCount();
        }
    }

    NotatedMark& addBarLine(BarLineType type, int tick, int staff, bool visible)
    {
        NotatedMark mark;
        mark.kind = NotatedMarkKind::BarLine;
        mark.tick = tick;
        mark.endTick = tick;
        mark.staff = staff;
        mark.visible = visible;
        mark.barLineType = type;
        m_marks.push_back(mark);
        return m_marks.back();
    }

    // A segment holds one bar line per staff: one mark where all staves have the same type, else one per staff.
    void readBarLines(const Segment* s, const Measure* m, bool inRange)
    {
        const int tick = s->tick().ticks();
        std::vector<const BarLine*> lines;
        std::set<BarLineType> types;
        bool anyVisible = false;
        bool allGenerated = true;
        for (const EngravingItem* e : s->elist()) {
            if (e && e->isBarLine()) {
                lines.push_back(toBarLine(e));
                types.insert(lines.back()->barLineType());
                anyVisible = anyVisible || e->visible();
                allGenerated = allGenerated && e->generated();
            }
        }
        const int count = tick == m->endTick().ticks() ? m->repeatCount() : 0;
        const auto add = [&](BarLineType type, int staff, bool visible, bool generated) {
            if (type == BarLineType::END_START_REPEAT) {   // two signs in one: each is its own mark
                if (inRange) {
                    addBarLine(BarLineType::END_REPEAT, tick, staff, visible).repeatCount = count;
                    addBarLine(BarLineType::START_REPEAT, tick, staff, visible);
                }
            } else if (type == BarLineType::START_REPEAT) {   // opens what follows, inside a measure too
                if (opensInRange(tick)) {
                    addBarLine(type, tick, staff, visible);
                }
            } else if (type == BarLineType::END_REPEAT) {
                if (inRange) {
                    addBarLine(type, tick, staff, visible).repeatCount = count;
                }
            } else if (type != BarLineType::NORMAL && inRange) {
                addBarLine(type, tick, staff, visible).drawnByLayout = generated;
            }
        };
        if (types.size() == 1) {
            add(*types.begin(), -1, anyVisible, allGenerated);
        } else {
            for (const BarLine* line : lines) {
                add(line->barLineType(), static_cast<int>(line->staffIdx()), line->visible(), line->generated());
            }
        }
    }

    void readAnnotations(const Segment* s)
    {
        const int tick = s->tick().ticks();
        for (const EngravingItem* a : s->annotations()) {
            if (!a) {
                continue;
            }
            if (a->isFermata()) {
                NotatedMark mark = markAt(NotatedMarkKind::Fermata, tick, a);
                mark.voice = static_cast<int>(a->voice());
                attachFermata(mark, s, a->track());
                m_marks.push_back(mark);
            } else if (a->isTextBase() && !a->isHarmony()) {
                const std::string text = toTextBase(a)->plainText().toStdString();
                const TempoWords words = tempoWords(text);
                if (a->isTempoText() || words.found) {
                    NotatedMark mark = markAt(NotatedMarkKind::Tempo, tick, a);
                    mark.tempoChange = words.change;
                    mark.recognizedByWords = !a->isTempoText();
                    mark.text = text;
                    m_marks.push_back(mark);
                }
            }
        }
    }

    void attachFermata(NotatedMark& mark, const Segment* s, track_idx_t track)
    {
        if (s->isType(SegmentType::BarLineType)) {
            mark.attachment = MarkAttachment::BarLine;
            return;
        }
        if (!s->isChordRestType()) {
            return;
        }
        const ChordRest* cr = s->cr(track);
        const track_idx_t firstTrack = track - track % VOICES;
        for (track_idx_t t = firstTrack; !cr && t < firstTrack + VOICES; ++t) {
            cr = s->cr(t);   // written on the staff, in a voice that has nothing here
        }
        if (!cr) {
            return;
        }
        mark.voice = static_cast<int>(cr->voice());
        mark.endTick = cr->tick().ticks() + cr->actualTicks().ticks();
        if (!cr->isChord()) {
            mark.attachment = MarkAttachment::Rest;
            return;
        }
        mark.attachment = MarkAttachment::Notes;
        for (const Note* n : toChord(cr)->notes()) {
            const Chord* last = n->lastTiedNote()->chord();
            if (last != cr) {
                recordTiesAhead(n, m_end);
                mark.endTick = std::max(mark.endTick, last->tick().ticks() + last->actualTicks().ticks());
            }
        }
    }

    // A signature is there at each system's start too: a change is one that differs from the one in force before it.
    void readKeySignatures(const Segment* s)
    {
        const int tick = s->tick().ticks();
        if (tick <= 0) {
            return;
        }
        for (const EngravingItem* e : s->elist()) {
            if (!e || !e->isKeySig() || !e->staff()) {
                continue;
            }
            const KeySigEvent before = e->staff()->keySigEvent(Fraction::fromTicks(tick - 1));
            recordRead(ReadPlace::PointLookup, tick - 1);
            recordRead(SharedRead::Lookup, tick - 1);
            const KeySigEvent& now = toKeySig(e)->keySigEvent();
            // concert signatures: a transposing instrument's change alone is none
            if (now.concertKey() != before.concertKey() || now.custom() != before.custom()
                || now.isAtonal() != before.isAtonal()) {
                m_marks.push_back(markAt(NotatedMarkKind::KeySignatureChange, tick, e));
            }
        }
    }

    // Pedal marks and tempo lines.
    void readLines()
    {
        const SpannerMap::IntervalList found = m_score->spannerMap().findOverlapping(m_start, m_end);
        for (const auto& interval : found) {
            const Spanner* spanner = interval.value;
            if (!spanner || !spanner->isTextLineBase()) {
                continue;
            }
            const int tick = spanner->tick().ticks();
            const int endTick = spanner->tick2().ticks();
            recordRead(SharedRead::LineEnd, tick, spanner);
            recordRead(SharedRead::LineEnd, endTick, spanner);
            // the index takes the range as closed; a line that ends where the range starts is not in it
            if (tick >= m_end || (endTick <= m_start && tick < m_start)) {
                continue;
            }
            const TextLineBase* line = toTextLineBase(spanner);
            if (spanner->isPedal()) {
                NotatedMark mark = markAt(NotatedMarkKind::Pedal, tick, spanner);
                mark.endTick = endTick;
                const muse::String& begin = line->beginText();
                mark.pedal = begin == u"<sym>keyboardPedalSost</sym>" || begin == u"<sym>keyboardPedalS</sym>"
                             ? PedalKind::Sostenuto : PedalKind::Damper;
                m_marks.push_back(mark);
                continue;
            }
            const std::string text = withoutTags(line->beginText().toStdString());
            const TempoWords words = tempoWords(text);
            const bool tempoLine = spanner->isGradualTempoChange();
            if (tempoLine || words.found) {
                NotatedMark mark = markAt(NotatedMarkKind::Tempo, tick, spanner);
                mark.endTick = endTick;
                mark.tempoChange = tempoLine ? toGradualTempoChange(spanner)->tempoChangeType() : words.change;
                mark.recognizedByWords = !tempoLine;
                mark.text = text;
                m_marks.push_back(mark);
            }
        }
    }

    const Score* m_score = nullptr;
    int m_start = 0;
    int m_end = 0;
    std::vector<NotatedMark> m_marks;
};

std::vector<ChangePoint> readChangePoints(const Score* score, int start, int end, const std::vector<NotatedMark>& marks)
{
    const NoteModel model = NoteModel::build(score, start, end);
    const auto silent = [&](int from, int to) {
        const std::vector<const NoteEvent*> notes = model.overlapping(from, to);
        return std::none_of(notes.begin(), notes.end(),
                            [](const NoteEvent* n) { return n->plays && n->visible && n->staffEligible; });
    };

    std::vector<ChangePoint> points;
    const std::vector<slicing::Slice> slices = slicing::changePointSlices(model);
    for (const slicing::Slice& slice : slices) {
        points.push_back({ slice.start, silent(slice.start, slice.end), {} });
    }
    if (!slices.empty() && slices.back().end < end) {
        points.push_back({ slices.back().end, true, {} });   // the last release: nothing sounds after it
    }

    for (std::size_t i = 0; i < marks.size(); ++i) {
        if (marks[i].kind != NotatedMarkKind::Pedal) {
            continue;
        }
        const auto before = [](const ChangePoint& p, int tick) { return p.tick < tick; };
        const auto last = std::lower_bound(points.begin(), points.end(), marks[i].endTick, before);
        for (auto p = std::lower_bound(points.begin(), points.end(), marks[i].tick, before); p < last; ++p) {
            p->pedalMarks.push_back(static_cast<int>(i));
        }
    }
    return points;
}

} // namespace

bool operator==(const NotatedMark& a, const NotatedMark& b)
{
    return fields(a) == fields(b);
}

NotatedMarks readMarksOnly(const Score* score, int startTick, int endTick)
{
    NotatedMarks out;
    const Measure* first = score ? firstMeasureOf(score) : nullptr;
    if (!first) {
        return out;
    }
    out.startTick = std::max(startTick, first->tick().ticks());
    out.endTick = std::min(endTick, scoreEndTick(score));
    if (out.startTick >= out.endTick) {
        out.endTick = out.startTick;
        return out;
    }
    out.marks = Reader(score, out.startTick, out.endTick).read();
    return out;
}

NotatedMarks readNotatedMarks(const Score* score, int startTick, int endTick)
{
    NotatedMarks out = readMarksOnly(score, startTick, endTick);
    if (out.startTick < out.endTick) {
        out.changePoints = readChangePoints(score, out.startTick, out.endTick, out.marks);
    }
    return out;
}

NotatedMarks readNotatedMarks(const Score* score)
{
    const Measure* first = score ? firstMeasureOf(score) : nullptr;
    if (!first) {
        return {};
    }
    return readNotatedMarks(score, first->tick().ticks(), scoreEndTick(score));
}

} // namespace mu::composing::analysis::notemodel
