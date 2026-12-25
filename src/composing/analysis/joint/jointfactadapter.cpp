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

#include "jointfactadapter.h"

#include <algorithm>
#include <cmath>
#include <optional>
#include <set>
#include <tuple>
#include <unordered_map>
#include <utility>

// L1 published fact surface — the ONLY note-fact source (OI-180: no module-private raw-note walk).
#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/notemodel/notatedmarks.h"        // the sustain-pedal marks
#include "composing/analysis/scoreharvest/metricweights.h"    // regionMetricWeightForOnsetTick

// The score's STRUCTURAL facts (measure layout, initial key signature/mode, meter). No note read.
#include "engraving/dom/measure.h"
#include "engraving/dom/part.h"
#include "engraving/dom/score.h"
#include "engraving/dom/sig.h"
#include "engraving/dom/staff.h"
#include "engraving/types/fraction.h"
#include "engraving/dom/pitchspelling.h"     // Tpc::TPC_C (line-of-fifths origin)
#include "engraving/types/types.h"           // Key, KeyMode

namespace mu::composing::analysis::joint {

namespace {
using namespace mu::engraving;
namespace nm = mu::composing::analysis::notemodel;
namespace ebr = mu::composing::analysis::engravingbridge;

// The pinned corpus tick convention (music21_batch.py / note_events.json ticks_per_quarter; the ★R1
// four-beat window and the whole module assume it — load_pieces STOPs if note_events disagrees).
constexpr int kTicksPerQuarter = 480;

// metric-class codes (gen_note_events._MC): downbeat / mid_strong / other_tactus / sub_tactus.
enum { MC_DOWNBEAT = 0, MC_MID_STRONG = 1, MC_OTHER_TACTUS = 2, MC_SUB_TACTUS = 3 };
// melodic codes (gen_note_events._MV): none / step / leap.
enum { MV_NONE = 0, MV_STEP = 1, MV_LEAP = 2 };

double round4(double x)
{
    return std::round(x * 10000.0) / 10000.0;   // == Python round(x, 4)
}

// gen_label_tables._beat_class over a (round-4'd) 1-indexed quarter-beat. When n_quarter is falsy
// (no meter) gen_note_events forces sub_tactus.
int beatClass(double pos, int nQuarter)
{
    if (nQuarter <= 0) {
        return MC_SUB_TACTUS;
    }
    if (pos != std::trunc(pos)) {          // Python: pos != int(pos)
        return MC_SUB_TACTUS;
    }
    const int ib = static_cast<int>(pos);
    if (ib == 1) {
        return MC_DOWNBEAT;
    }
    if (ib == 3 && nQuarter == 4) {
        return MC_MID_STRONG;
    }
    return MC_OTHER_TACTUS;
}

// ── the METRICAL GRID (music21's measure/beat model) ─────────────────────────────────────────────
// music21's .measureNumber and .beat follow the TIME-SIGNATURE metrical grid — downbeats every
// nominal-measure length, offset by the anacrusis — NOT MuseScore's Measure objects. MuseScore creates
// an extra Measure at each chorale PHRASE-SPLIT barline (a partial measure ending a phrase mid-bar),
// which music21 folds back into the metrical measure. So a MuseScore-measure walk (numbering, boundary)
// diverges from music21 from the first phrase-split on. We reconstruct the metrical grid instead:
//   * anacrusis A = the leading pickup's actual length (firstMeasure->ticks() when it is < nominal);
//     the pickup is metrical measure 0 spanning [0, A); measure k>=1 downbeats at A + (k-1)*L.
//   * a note's music21 .beat is (tick - downbeat)/quarter + 1, PADDED for the pickup (paddingLeft =
//     nominal - A) so a pickup note lands on its would-be full-measure beat.
//   * the event lattice's beat (_tick_to_measure_beat) is the SAME grid but UNPADDED.
// The note .beat uses the time-signature BEAT UNIT (half-note for X/2, dotted-quarter for compound X/8),
// not the quarter. The measure NUMBER: a leading pickup is metrical measure 0 (excluded from the decode)
// and real measures are 1,2,3,... — matching music21 for the common convention (the xml numbers the
// pickup 0). Two number-only divergence classes are NOT mechanically recoverable from MuseScore (which
// does not preserve the xml <measure number>): editorial pickup-numbered-1 (bwv113.8) and repeat/reset
// or misnumbered xml numbers (bwv324 repeats numbers 1..9; bwv261 misnumbers). Both are cosmetic EXCEPT
// the pickup-numbered-1 ==0 case (reported).
//
// The grid is kept as its STRETCHES, runs of measures of one length: one per change of meter, and the pickup's. Any
// measure's downbeat and number follow by arithmetic, so no measure is counted and none outside a request is read.
struct GridStretch {
    int downbeat;   // of its first measure
    int number;     // of its first measure
    int length;     // of each measure, in ticks
    int count;      // of measures
    int beatDur;
};

struct GridMeas { int downbeat; int end; int number; int beatDur; };

struct Grid {
    std::vector<GridStretch> stretches;   // never empty; ascending
    int anacrusis = 0;            // A: pickup length (0 if no pickup)
    bool hasPickup = false;       // then measure 0 is the pickup, and only then is there a measure 0
    int pickupNominal = 0;        // the pickup measure's nominal length (for the paddingLeft)
    int scoreEnd = 0;
};

const Measure* measureAt(const Score* sc, int tick)
{
    nm::recordRead(nm::ReadPlace::PointLookup, tick);
    return nm::measureAt(sc, tick);
}

// music21 beatDuration in ticks: compound meters (denominator 8, numerator a multiple of 3 > 3) beat in
// dotted-quarter units (720t); simple meters beat in the denominator note value ((4/den)*480t).
int beatDurTicks(int numerator, int denominator)
{
    if (denominator <= 0) {
        return kTicksPerQuarter;
    }
    if (denominator == 8 && numerator > 3 && numerator % 3 == 0) {
        return 3 * (4 * kTicksPerQuarter / 8);   // dotted quarter = 720
    }
    return 4 * kTicksPerQuarter / denominator;   // 4/4->480, 3/2->960, 3/8->240
}

// Build the metrical grid: downbeats every nominal-measure length, offset by the anacrusis (music21's
// time-signature grid, which its native .beat follows and which folds chorale phrase-split half-measures
// back into one metrical measure). Meter changes (the multi-meter stems) shift the nominal length + beat
// unit per segment. The pickup is metrical measure 0. Pieces whose xml measure structure is pathological
// (misnumbered/repeat-reset numbers, irregular non-split measures) drift — the reported note-mc class.
// The meter changes are the score's time-signature map, which has an entry wherever a measure's nominal time
// signature differs from the one before it (and at irregular measures, with the same nominal).
Grid buildGrid(const Score* sc)
{
    Grid g;
    const Measure* first = nm::firstMeasureOf(sc);
    if (!first) {
        g.stretches.push_back({ 0, 1, 0, 1, kTicksPerQuarter });
        return g;
    }
    // meter segments: (startTick, nominalLen, beatDur), recorded at each meter change
    struct Seg { int start; int nominal; int beatDur; };
    std::vector<Seg> segs;
    for (const auto& change : *sc->sigmap()) {
        nm::recordRead(nm::ReadPlace::PointLookup, change.first);
        nm::recordRead(nm::SharedRead::MeterChange, change.first);
        const Fraction ts = change.second.nominal();
        const int nl = ts.ticks();
        if (nl <= 0) {
            continue;
        }
        const int bd = beatDurTicks(ts.numerator(), ts.denominator());
        if (segs.empty() || segs.back().nominal != nl || segs.back().beatDur != bd) {
            segs.push_back({ change.first, nl, bd });
        }
    }
    g.scoreEnd = nm::scoreEndTick(sc);
    nm::recordRead(nm::ReadPlace::PointLookup, first->tick().ticks());
    const int firstNominal = first->timesig().ticks();
    const int firstActual = first->ticks().ticks();
    if (firstNominal > 0 && firstActual > 0 && firstActual < firstNominal) {
        g.hasPickup = true;
        g.anacrusis = firstActual;
        g.pickupNominal = firstNominal;
    }
    int number = 1;
    int pos = 0;
    if (g.hasPickup) {                         // pickup = metrical measure 0
        g.stretches.push_back({ 0, 0, g.anacrusis, 1,
                                (!segs.empty() && segs.front().start <= 0) ? segs.front().beatDur : kTicksPerQuarter });
        pos = g.anacrusis;
    }
    for (size_t i = 0; pos < g.scoreEnd; ++i) {
        // the meter in force at `pos`: the last change at or before it
        while (i + 1 < segs.size() && segs[i + 1].start <= pos) {
            ++i;
        }
        if (i >= segs.size() || segs[i].start > pos) {
            break;
        }
        // downbeats every nominal length, up to the first one at or past the next change
        const int until = (i + 1 < segs.size()) ? std::min(g.scoreEnd, segs[i + 1].start) : g.scoreEnd;
        const int count = (until - pos + segs[i].nominal - 1) / segs[i].nominal;
        g.stretches.push_back({ pos, number, segs[i].nominal, count, segs[i].beatDur });
        pos += count * segs[i].nominal;
        number += count;
    }
    if (g.stretches.empty()) {
        g.stretches.push_back({ 0, 1, 0, 1, kTicksPerQuarter });
    }
    return g;
}

GridMeas measureOfStretch(const GridStretch& s, int index)
{
    const int downbeat = s.downbeat + index * s.length;
    return { downbeat, downbeat + s.length, s.number + index, s.beatDur };
}

// The metrical measure that holds `tick` (the first one for a tick before it, the last one for a tick past it).
GridMeas gridMeasureAt(const Grid& g, int tick, nm::ReadPlace place = nm::ReadPlace::GridFill)
{
    nm::recordRead(place, tick);
    const auto next = std::upper_bound(g.stretches.begin(), g.stretches.end(), tick,
                                       [](int t, const GridStretch& s) { return t < s.downbeat; });
    const GridStretch& s = (next == g.stretches.begin()) ? *next : *(next - 1);
    const int index = (s.length > 0 && tick > s.downbeat) ? std::min((tick - s.downbeat) / s.length, s.count - 1) : 0;
    return measureOfStretch(s, index);
}

// The metrical measure numbered `number`, or none past the last one.
std::optional<GridMeas> gridMeasureNumbered(const Grid& g, int number)
{
    for (const GridStretch& s : g.stretches) {
        if (number < s.number + s.count) {
            const GridMeas m = measureOfStretch(s, std::max(0, number - s.number));
            nm::recordRead(nm::ReadPlace::GridFill, m.downbeat);
            return m;
        }
    }
    return std::nullopt;
}

int measureNumberOf(const Grid& g, int tick)
{
    return gridMeasureAt(g, tick).number;
}

// music21 native .beat of a note at `onset`: metrical-grid position in the time-signature BEAT UNIT,
// PADDED for the leading pickup (paddingLeft = the pickup's nominal - actual, in ticks).
double notePaddedBeat(const Grid& g, const GridMeas& m, int onset)
{
    const int bd = (m.beatDur > 0) ? m.beatDur : kTicksPerQuarter;
    double offset = static_cast<double>(onset - m.downbeat);
    if (m.number == 0 && g.hasPickup) {
        offset += static_cast<double>(g.pickupNominal - g.anacrusis);
    }
    return round4(offset / bd + 1.0);
}

// ── the EVENT lattice's measure/beat (music21 gen_note_events._tick_to_measure_beat over _measure_map) ──
// gen_note_events computes the EVENT measure/beat NOT from native .beat but from
// _measure_map(score.parts[0]) = {measure.number: start_tick}. For a suffix-split pair "N"/"Na"
// music21's .number returns the SAME base int N for both, so the dict OVERWRITES and keeps the LATER
// ("Na") start — a real music21-extraction quirk (the event grid then differs from the note grid on
// split-measure pieces: 209/326 stems). We reproduce it EXACTLY: each MuseScore measure's music21 base
// number IS its start's metrical-grid measure number (a suffix continuation shares the grid measure of
// its partner), so {base_number -> last MuseScore-measure start} == music21's _measure_map. The beat is
// then (tick - the-last-start-<=-tick) / quarter + 1, and the measure is that entry's base number.
//
// The map is never built. Base numbers never decrease from measure to measure, so the entry of the ticks of one
// MuseScore measure M follows from M: M's own when no later measure has its number; else the entry before it, the
// last measure that starts before M's grid measure; else, M being in the score's first grid measure, the map's
// first entry, the last measure that starts in it (then the beat is below 1).
struct EventMeasure {
    int from;        // M's start: the entry below serves its ticks
    int start;       // the entry's start tick
    int number;      // the entry's base number
};

EventMeasure eventMeasureOf(const Score* sc, const Grid& g, const Measure* m)
{
    const int from = m->tick().ticks();
    const int end = m->endTick().ticks();
    const GridMeas own = gridMeasureAt(g, from);
    if (end >= g.scoreEnd || gridMeasureAt(g, end).number != own.number) {
        return { from, from, own.number };
    }
    const Measure* entry = own.downbeat > 0 ? measureAt(sc, own.downbeat - 1) : nullptr;
    if (!entry) {
        entry = measureAt(sc, std::min(own.end, g.scoreEnd) - 1);
    }
    const int start = entry ? entry->tick().ticks() : from;
    return { from, start, gridMeasureAt(g, start).number };
}

// The entries for the measures from `first` to `last`.
std::vector<EventMeasure> eventMeasures(const Score* sc, const Grid& g, const Measure* first, const Measure* last)
{
    std::vector<EventMeasure> out;
    nm::beginReadPass(nm::ReadPlace::BarMap);
    for (const Measure* m = first; m; m = (m == last) ? nullptr : nm::measureAfter(m, last->endTick().ticks())) {
        nm::recordRead(nm::ReadPlace::BarMap, m->tick().ticks());
        out.push_back(eventMeasureOf(sc, g, m));
    }
    return out;
}

// _tick_to_measure_beat: (measure number, beat) of an event that starts at `tick`.
std::pair<int, double> eventMeasureBeat(const std::vector<EventMeasure>& measures, int tick)
{
    if (measures.empty()) {
        return { 0, 1.0 };
    }
    const auto next = std::upper_bound(measures.begin(), measures.end(), tick,
                                       [](int t, const EventMeasure& m) { return t < m.from; });
    const EventMeasure& m = (next == measures.begin()) ? *next : *(next - 1);
    return { m.number, round4(static_cast<double>(tick - m.start) / kTicksPerQuarter + 1.0) };
}

// gen_note_events._melodic: step (<=2 semitones) / leap (>2) / none, against the temporally-adjacent
// same-PART note. `pn` is the part's notes as (onset, dur, midi), SORTED by (onset, midi). `dir` -1 =
// approach (previous distinct onset), +1 = departure (next distinct onset). The adjacent note is the
// min-|Δmidi| member of that onset group; "none" unless it is temporally contiguous (no rest gap).
int melodic(const std::vector<std::tuple<int, int, int> >& pn, size_t i, int dir)
{
    const int curOnset = std::get<0>(pn[i]);
    const int curDur = std::get<1>(pn[i]);
    const int curMidi = std::get<2>(pn[i]);

    // the adjacent distinct onset (max earlier for approach, min later for departure)
    bool have = false;
    int adjOnset = 0;
    for (const auto& nd : pn) {
        const int o = std::get<0>(nd);
        if (dir < 0 ? (o < curOnset) : (o > curOnset)) {
            if (!have || (dir < 0 ? (o > adjOnset) : (o < adjOnset))) {
                adjOnset = o;
                have = true;
            }
        }
    }
    if (!have) {
        return MV_NONE;
    }
    // among the group at adjOnset, the min-|Δmidi| note
    bool picked = false;
    int otherDur = 0, otherMidi = 0;
    for (const auto& nd : pn) {
        if (std::get<0>(nd) != adjOnset) {
            continue;
        }
        const int md = std::get<2>(nd);
        if (!picked || std::abs(md - curMidi) < std::abs(otherMidi - curMidi)) {
            otherDur = std::get<1>(nd);
            otherMidi = md;
            picked = true;
        }
    }
    const bool contiguous = (dir < 0) ? (adjOnset + otherDur == curOnset)
                                      : (curOnset + curDur == adjOnset);
    if (!contiguous) {
        return MV_NONE;
    }
    return (std::abs(otherMidi - curMidi) <= 2) ? MV_STEP : MV_LEAP;
}

// The sustain-pedal spans that overlap [startTick, endTick), per staff.
ebr::PedalWindowsByStaff sustainPedals(const Score* score, int startTick, int endTick)
{
    ebr::PedalWindowsByStaff out;
    for (const nm::NotatedMark& m : nm::readMarksOnly(score, startTick, endTick).marks) {   // by start, end
        if (m.kind == nm::NotatedMarkKind::Pedal && m.pedal == nm::PedalKind::Damper && m.staff >= 0 && m.endTick > m.tick) {
            out[static_cast<size_t>(m.staff)].push_back({ m.tick, m.endTick });
        }
    }
    return out;
}

// The model's notes, less the excluded staves', for `sounding`.
std::vector<ebr::WeighedNote> soundingNotes(const nm::NoteModel& model, const ebr::PedalWindowsByStaff& pedals,
                                            const std::set<size_t>& excludeStaves)
{
    std::vector<ebr::WeighedNote> out;
    out.reserve(model.notes().size());
    std::optional<std::pair<int, double> > last;   // the notes come by onset: one lookup for each
    for (const nm::NoteEvent& e : model.notes()) {
        const size_t staff = static_cast<size_t>(e.staff);
        if (excludeStaves.count(staff)) {
            continue;                       // as in the decode's input (OI-204)
        }
        double weight = 0.0;
        if (pedals.count(staff)) {          // only a pedal's tail reads it
            if (!last || last->first != e.onset) {
                nm::recordRead(nm::ReadPlace::PointLookup, e.onset);
                nm::recordRead(nm::SharedRead::SoundingOnset, e.onset);   // the lookup is metricweights.cpp's
                last = { e.onset, scoreharvest::regionMetricWeightForOnsetTick(model.score(), e.onset) };
            }
            weight = last->second;
        }
        out.push_back({ e, weight });
    }
    return out;
}

AdapterFacts scoreFactsOf(const Score* score, const std::string& stem)
{
    AdapterFacts fx;
    // meter / n_quarter / multi-meter (gen_note_events._time_signature): first time signature; distinct
    // (numerator, denominator) across measures. n_quarter = numerator*4/denominator (quarter-beats).
    std::set<std::pair<int, int> > sigs;
    if (const Measure* first = nm::firstMeasureOf(score)) {
        for (const auto& change : *score->sigmap()) {
            nm::recordRead(nm::ReadPlace::PointLookup, change.first);
            nm::recordRead(nm::SharedRead::MeterChange, change.first);
            const Fraction ts = change.second.nominal();
            if (ts.numerator() > 0 && ts.denominator() > 0) {
                sigs.insert({ ts.numerator(), ts.denominator() });
            }
        }
        if (!sigs.empty()) {
            nm::recordRead(nm::ReadPlace::PointLookup, first->tick().ticks());
            const Fraction ts0 = first->timesig();
            fx.meterBeats = ts0.numerator();
            fx.meterBeatType = ts0.denominator();
            fx.piece.nQuarter = ts0.numerator() * 4 / ts0.denominator();
        }
    }
    fx.multiMeter = sigs.size() > 1;

    // signature fifths + declared mode — the initial KeySigEvent (regionanalyzer.cpp pattern; the
    // Stage-4a <mode> import). read_xml_header reads the FIRST <fifths>/<mode>; staff 0 at tick 0.
    if (score->nstaves() > 0 && score->staff(0)) {
        nm::recordRead(nm::SharedRead::Lookup, 0);
        const KeySigEvent kse = score->staff(0)->keySigEvent(Fraction(0, 1));
        fx.sigFifths = static_cast<int>(kse.concertKey());
        const KeyMode km = kse.mode();
        if (km == KeyMode::MAJOR || km == KeyMode::IONIAN) {
            fx.declaredMode = "major";
        } else if (km == KeyMode::MINOR || km == KeyMode::AEOLIAN) {
            fx.declaredMode = "minor";
        }
    }
    fx.piece.stem = stem;
    fx.ok = true;
    return fx;
}
} // namespace

AdapterFacts buildScoreFacts(const mu::engraving::Score* score, const std::string& stem)
{
    if (!score) {
        AdapterFacts fx;
        fx.error = "null score";
        return fx;
    }
    return scoreFactsOf(score, stem);
}

ScoreBars scoreBars(const mu::engraving::Score* score)
{
    ScoreBars bars;
    if (!score || !nm::firstMeasureOf(score)) {
        return bars;
    }
    const Grid g = buildGrid(score);
    bars.first = std::max(1, g.stretches.front().number);
    bars.last = gridMeasureAt(g, nm::lastMeasureOf(score)->tick().ticks(), nm::ReadPlace::PointLookup).number;
    bars.endTick = g.scoreEnd;
    return bars;
}

int barStartTick(const mu::engraving::Score* score, int bar)
{
    if (!score || !nm::firstMeasureOf(score)) {
        return 0;
    }
    const Grid g = buildGrid(score);
    if (bar <= g.stretches.front().number) {
        return 0;
    }
    // the last measure that starts in the bar (the event numbers' own rule, above)
    while (const std::optional<GridMeas> wanted = gridMeasureNumbered(g, bar)) {
        const Measure* m = measureAt(score, std::min(wanted->end, g.scoreEnd) - 1);
        if (!m) {
            break;
        }
        if (measureNumberOf(g, m->tick().ticks()) >= bar) {
            return m->tick().ticks();
        }
        // none does: a longer measure covers the bar. Take the measure after it.
        const int next = m->endTick().ticks();
        if (next >= g.scoreEnd) {
            break;
        }
        bar = measureNumberOf(g, next);
    }
    return g.scoreEnd;
}

Piece subPieceOfEvents(const Piece& whole, int eventLo, int eventHi)
{
    Piece sp;
    sp.stem = whole.stem;
    sp.nQuarter = whole.nQuarter;
    for (int e = eventLo; e < eventHi; ++e) {
        sp.events.push_back(whole.events[static_cast<size_t>(e)]);
        for (int idx : whole.notesByEvent[static_cast<size_t>(e)]) {
            sp.notes.push_back(whole.notes[static_cast<size_t>(idx)]);
        }
    }
    sp.prepare();
    return sp;
}

AdapterFacts buildAdapterFacts(const mu::engraving::Score* score, const std::string& stem,
                               const std::set<size_t>& excludeStaves)
{
    return buildAdapterFacts(score, stem, AnalysisSpan::wholeScore(), excludeStaves);
}

AdapterFacts buildAdapterFacts(const mu::engraving::Score* score, const std::string& stem, const AnalysisSpan& span,
                               const std::set<size_t>& excludeStaves)
{
    using namespace mu::engraving;

    if (score && !span.isWholeScore() && span.startTick() >= span.endTick()) {
        AdapterFacts empty;
        empty.error = "empty span: [" + std::to_string(span.startTick()) + ", " + std::to_string(span.endTick()) + ")";
        return empty;
    }
    AdapterFacts fx = buildScoreFacts(score, stem);
    if (!fx.ok) {
        return fx;
    }
    const int nQuarter = fx.piece.nQuarter;

    // ── the span's measures ───────────────────────────────────────────────────────────────────────
    const Measure* const scoreFirst = nm::firstMeasureOf(score);
    const Measure* const scoreLast = nm::lastMeasureOf(score);
    nm::beginReadPass(nm::ReadPlace::GridFill);
    const Grid grid = buildGrid(score);
    const Measure* first = scoreFirst;
    const Measure* last = scoreLast;
    if (!span.isWholeScore()) {
        const bool outside = span.startTick() >= grid.scoreEnd || span.endTick() <= 0;
        first = outside ? nullptr : measureAt(score, std::max(0, span.startTick()));
        last = outside ? nullptr : measureAt(score, std::min(span.endTick(), grid.scoreEnd) - 1);
    }
    if (!first || !last) {
        fx.piece.prepare();                 // no measure: no note
        return fx;
    }
    fx.startsInFirstMeasure = first == scoreFirst;

    // staff -> Part index (== music21 part index). For this SATB corpus each Part is one staff, so
    // part == staff; using the Part index is the general music21-part-grouping rule (a multi-staff
    // part would group all its staves, as music21's part.recurse().notes does).
    std::unordered_map<int, int> staffToPart;
    {
        std::unordered_map<const Part*, int> partIndex;
        const std::vector<Part*>& parts = score->parts();
        for (size_t pi = 0; pi < parts.size(); ++pi) {
            partIndex[parts[pi]] = static_cast<int>(pi);
        }
        for (size_t s = 0; s < score->nstaves(); ++s) {
            const Staff* st = score->staff(s);
            const Part* pt = st ? st->part() : nullptr;
            const auto it = pt ? partIndex.find(pt) : partIndex.end();
            staffToPart[static_cast<int>(s)] = (it != partIndex.end()) ? it->second : static_cast<int>(s);
        }
    }

    // ── notes from the L1 published surface (notatedNotes — tie-UNRESOLVED atoms) ─────────────────
    // The span's measures, the one before and the downbeat of the one after. A written note ends inside its own
    // measure, so every note sounding in a measure begins in it, and only a note that touches another one, thus of the
    // same measure or across one barline, can give it an approach or departure (melodic, above).
    const Measure* const before = nm::measureBefore(first);
    const int readStart = (before ? before : first)->tick().ticks();
    // The model starts earlier when a sustain pedal held into the span does: what was struck since then may still sound
    // (`sounding`). The facts below are made from `readStart` on, whatever the pedal.
    fx.sounding.pedals = sustainPedals(score, first->tick().ticks(), last->endTick().ticks());
    int modelStart = readStart;
    for (const auto& staffPedals : fx.sounding.pedals) {
        modelStart = std::min(modelStart, staffPedals.second.front().startTick);   // the earliest of the staff
    }
    modelStart = std::max(modelStart, std::min(readStart, first->tick().ticks() - ebr::kPedalTailLookBackTicks));
    const nm::PedalLookBack lookBack(readStart);   // what is read before it is read for the pedal
    const nm::NoteModel model = nm::NoteModel::build(score, modelStart,
                                                     last == scoreLast ? grid.scoreEnd : last->endTick().ticks() + 1);
    fx.sounding.notes = soundingNotes(model, fx.sounding.pedals, excludeStaves);

    std::vector<NoteRec> notes;
    notes.reserve(model.notatedNotes().size());
    nm::beginReadPass(nm::ReadPlace::FactNotes);
    for (const nm::NotatedNote& nn : model.notatedNotes()) {
        if (nn.onset < readStart) {
            continue;                       // read for `sounding` alone
        }
        nm::recordRead(nm::ReadPlace::FactNotes, nn.onset);
        if (nn.isGrace) {
            continue;                       // music21 skips grace (duration.quarterLength == 0 => dur<=0)
        }
        if (nn.duration <= 0) {
            continue;                       // music21: if dur <= 0: continue
        }
        if (excludeStaves.count(static_cast<size_t>(nn.staff))) {
            continue;                       // OI-204 input-scoping: an excluded (chord-track) staff's
                                            // notes never enter the fact surface — no self-feedback on
                                            // a populated chord track. Empty set skips nothing.
        }
        NoteRec n;
        n.onset = nn.onset;
        n.dur = nn.duration;
        n.pc = ((nn.pitch % 12) + 12) % 12;
        n.midi = nn.pitch;
        n.lof = nn.tpc - static_cast<int>(Tpc::TPC_C);
        const auto pit = staffToPart.find(nn.staff);
        n.part = (pit != staffToPart.end()) ? pit->second : nn.staff;
        const GridMeas bar = gridMeasureAt(grid, nn.onset);
        n.measure = bar.number;
        n.beat = notePaddedBeat(grid, bar, nn.onset);
        n.mc = beatClass(n.beat, nQuarter);
        n.ap = MV_NONE;                     // filled per-part below
        n.dp = MV_NONE;
        n.tied = nn.tieContinuation ? 1 : 0;
        n.ferm = nn.hasFermata ? 1 : 0;
        notes.push_back(n);
    }

    // melodic approach/departure — computed WITHIN each part (gen_note_events computes ap/dp on the
    // per-part note list sorted by (onset, midi), BEFORE the global sort).
    std::unordered_map<int, std::vector<size_t> > byPart;
    for (size_t k = 0; k < notes.size(); ++k) {
        byPart[notes[k].part].push_back(k);
    }
    for (auto& kv : byPart) {
        std::vector<size_t>& idxs = kv.second;
        std::sort(idxs.begin(), idxs.end(), [&](size_t a, size_t b) {
            return notes[a].onset != notes[b].onset ? notes[a].onset < notes[b].onset
                                                    : notes[a].midi < notes[b].midi;
        });
        std::vector<std::tuple<int, int, int> > pn;
        pn.reserve(idxs.size());
        for (size_t gi : idxs) {
            pn.emplace_back(notes[gi].onset, notes[gi].dur, notes[gi].midi);
        }
        for (size_t i = 0; i < idxs.size(); ++i) {
            notes[idxs[i]].ap = melodic(pn, i, -1);
            notes[idxs[i]].dp = melodic(pn, i, +1);
        }
    }

    // final global order: (onset, part, midi) — gen_note_events.notes.sort.
    std::sort(notes.begin(), notes.end(), [](const NoteRec& a, const NoteRec& b) {
        if (a.onset != b.onset) {
            return a.onset < b.onset;
        }
        if (a.part != b.part) {
            return a.part < b.part;
        }
        return a.midi < b.midi;
    });

    // ── the event lattice (gen_note_events.extract_stem): minimal segments between consecutive
    // notated onsets/offsets with >=1 sounding note (the Pardo & Birmingham partition) ────────────
    const std::vector<EventMeasure> measures = eventMeasures(score, grid, first, last);
    bool eventBefore = false;               // the read holds an event before (after) the span
    bool eventAfter = false;
    std::set<int> boundSet;
    for (const NoteRec& n : notes) {
        boundSet.insert(n.onset);
        boundSet.insert(n.onset + n.dur);
    }
    const std::vector<int> bounds(boundSet.begin(), boundSet.end());

    std::vector<EventRec> events;
    nm::beginReadPass(nm::ReadPlace::EventLattice);
    for (size_t bi = 0; bi + 1 < bounds.size(); ++bi) {
        const int a = bounds[bi];
        const int b = bounds[bi + 1];
        bool anySounding = false;
        bool anyFerm = false;
        for (const NoteRec& n : notes) {
            if (n.onset <= a && n.onset + n.dur >= b) {
                anySounding = true;
                if (n.ferm != 0) {
                    anyFerm = true;
                }
            }
        }
        if (!anySounding) {
            continue;                       // a silent gap is not a harmonic event
        }
        if (!span.isWholeScore() && (b <= span.startTick() || a >= span.endTick())) {
            (b <= span.startTick() ? eventBefore : eventAfter) = true;
            continue;                       // not an event of the span
        }
        EventRec ev;
        ev.start = a;
        ev.end = b;
        const std::pair<int, double> mb = eventMeasureBeat(measures, a);
        ev.measure = mb.first;
        ev.beat = mb.second;
        ev.mc = beatClass(ev.beat, nQuarter);
        ev.ferm = anyFerm ? 1 : 0;
        events.push_back(ev);
        nm::recordRead(nm::ReadPlace::EventLattice, a);
    }

    // ── assemble the Piece ────────────────────────────────────────────────────────────────────────
    fx.reachesStart = first == scoreFirst && !eventBefore;
    fx.reachesEnd = last == scoreLast && !eventAfter;
    if (!fx.reachesStart || !fx.reachesEnd) {
        // a part of the score: the notes that sound in its events, a pickup's left out
        const int from = events.empty() ? 0 : events.front().start;
        const int to = events.empty() ? 0 : events.back().end;
        notes.erase(std::remove_if(notes.begin(), notes.end(), [&](const NoteRec& n) {
            return n.measure == 0 || n.onset >= to || n.onset + n.dur <= from;
        }), notes.end());
    }
    fx.piece.notes = std::move(notes);
    fx.piece.events = std::move(events);
    fx.piece.prepare();
    return fx;
}

} // namespace mu::composing::analysis::joint
