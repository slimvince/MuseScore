// R's measuring instrument (NOT part of the patch): dumps, for one score, what the old reader finds and what the
// new one finds, as one JSON object. The old reader runs as it is: its own .cpp is included under another namespace.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <limits>
#include <map>
#include <set>
#include <utility>
#include <vector>
#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/notemodel/notatedmarks.h"
#include "composing/analysis/slicing/slicer.h"
#include "composing/analysis/scoreharvest/metricweights.h"
#include "engraving/dom/breath.h"
#include "engraving/dom/engravingitem.h"
#include "engraving/dom/gradualtempochange.h"
#include "engraving/dom/keysig.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/score.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/spanner.h"
#include "engraving/dom/staff.h"
#include "engraving/types/types.h"
#define engravingbridge eb_probe
#include "composing/analysis/engravingbridge/phraseboundaryview.cpp"
#undef engravingbridge

namespace nm = mu::composing::analysis::notemodel;
namespace shv = mu::composing::analysis::scoreharvest;
namespace mu::composing::analysis::eb_probe {
std::set<int> realOld(const mu::engraving::Score* s, const NoteModel& m) { return collectMarkerTicks(s, m, PhraseBoundaryParams{}); }

// the same reader section by section, to name each tick's kind; its union must equal realOld
std::map<std::string, std::set<int>> byKind(const mu::engraving::Score* score, const NoteModel& model)
{
    using namespace mu::engraving;
    std::map<std::string, std::set<int>> k;
    const Measure* fm = score->firstMeasure();
    for (const Segment* s = fm->first(); s; s = s->next1())
        for (const EngravingItem* a : s->annotations()) {
            if (a && a->isFermata()) k["fermata"].insert(s->tick().ticks());
            if (a && a->isTempoText()) k["tempo"].insert(s->tick().ticks());
        }
    for (const Segment* s = fm->first(SegmentType::Breath); s; s = s->next1(SegmentType::Breath))
        for (const EngravingItem* e : s->elist())
            if (e && e->isBreath()) { k["breath"].insert(s->tick().ticks()); break; }
    int prev = std::numeric_limits<int>::min();
    if (score->nstaves() > 0 && score->staff(0)) prev = static_cast<int>(score->staff(0)->keySigEvent(Fraction(0, 1)).concertKey());
    for (const Segment* s = fm->first(SegmentType::KeySig); s; s = s->next1(SegmentType::KeySig)) {
        const KeySig* ks = nullptr;
        for (const EngravingItem* e : s->elist()) if (e && e->isKeySig()) { ks = toKeySig(e); break; }
        if (!ks) continue;
        const int key = static_cast<int>(ks->concertKey()), tick = s->tick().ticks();
        if (prev != std::numeric_limits<int>::min() && key != prev && tick > 0) k["keysig"].insert(tick);
        prev = key;
    }
    for (const Measure* m = fm; m; m = m->nextMeasure()) {
        const BarLineType bt = m->endBarLineType();
        if (bt == BarLineType::DOUBLE) k["bar2"].insert(m->endTick().ticks());
        if (bt == BarLineType::END) k["bar32"].insert(m->endTick().ticks());
        if (bt == BarLineType::END_REPEAT || bt == BarLineType::END_START_REPEAT) k["bar8"].insert(m->endTick().ticks());
        if (m->repeatStart()) k["bar4"].insert(m->tick().ticks());
    }
    for (const auto& sp : score->spanner()) {
        const Spanner* s = sp.second;
        if (!s || !s->isGradualTempoChange()) continue;
        switch (toGradualTempoChange(s)->tempoChangeType()) {
        case GradualTempoChangeType::Ritardando: case GradualTempoChangeType::Rallentando: case GradualTempoChangeType::Allargando:
        case GradualTempoChangeType::Calando: case GradualTempoChangeType::Lentando: case GradualTempoChangeType::Morendo:
        case GradualTempoChangeType::Smorzando: k["slowing"].insert(toGradualTempoChange(s)->tick2().ticks()); break;
        default: break;
        }
    }
    for (const slicing::Slice& sl : slicing::changePointSlices(model)) {
        if (sl.end - sl.start < PhraseBoundaryParams{}.minSilenceTicks) continue;
        bool any = false;
        for (const NoteEvent* n : model.overlapping(sl.start, sl.end)) any = any || (n && isEligible(*n));
        if (!any) k["silent"].insert(sl.start);
    }
    return k;
}
}

static std::string js(const std::string& s)
{
    std::string o = "\"";
    for (unsigned char c : s) { if (c == '"' || c == '\\') { o += '\\'; o += char(c); } else if (c < 32) o += ' '; else o += char(c); }
    return o + "\"";
}

void marksProbe(const mu::engraving::Score* sc, const std::string& path)
{
    namespace old = mu::composing::analysis::eb_probe;
    if (std::getenv("NM_LAYOUT")) const_cast<mu::engraving::Score*>(sc)->doLayout();
    const nm::NoteModel model = nm::NoteModel::build(sc);
    std::ofstream f(path, std::ios::binary);
    const auto ints = [&](const auto& c) { std::string s = "["; for (int t : c) s += (s.size() > 1 ? "," : "") + std::to_string(t); return s + "]"; };
    f << "{\"oldUnion\":" << ints(old::realOld(sc, model)) << ",\"old\":{";
    bool first = true;
    for (const auto& [k, v] : old::byKind(sc, model)) { f << (first ? "" : ",") << js(k) << ":" << ints(v); first = false; }
    const nm::NotatedMarks all = nm::readNotatedMarks(sc);
    const char* names[] = { "fermata", "breath", "caesura", "bar", "tempo", "keysig", "pedal" };
    f << "},\"start\":" << all.startTick << ",\"end\":" << all.endTick << ",\"marks\":[";
    for (size_t i = 0; i < all.marks.size(); ++i) {
        const nm::NotatedMark& m = all.marks[i];
        f << (i ? ",\n" : "\n") << "{\"kind\":\"" << names[int(m.kind)] << "\",\"tick\":" << m.tick << ",\"endTick\":" << m.endTick
          << ",\"staff\":" << m.staff << ",\"voice\":" << m.voice << ",\"visible\":" << m.visible << ",\"att\":" << int(m.attachment)
          << ",\"bar\":" << int(m.barLineType) << ",\"count\":" << m.repeatCount << ",\"layout\":" << m.drawnByLayout
          << ",\"change\":" << int(m.tempoChange) << ",\"words\":" << m.recognizedByWords << ",\"text\":" << js(m.text)
          << ",\"pedal\":" << int(m.pedal) << "}";
    }
    f << "],\"silent\":[";
    int held = 0, wrongHeld = 0; first = true;
    const auto yes = [](std::size_t) { return true; };
    const auto win = shv::buildPedalWindowIndex(sc, all.startTick, all.endTick, {}, yes);
    for (const nm::ChangePoint& p : all.changePoints) {
        if (p.allSilent) { f << (first ? "" : ",") << p.tick; first = false; }
        bool inOld = false;
        for (const auto& [st, ws] : win) for (const auto& w : ws) inOld = inOld || (w.startTick <= p.tick && p.tick < w.endTick);
        held += p.pedalHeld(); wrongHeld += p.pedalHeld() != inOld;
    }
    f << "],\"changePoints\":" << all.changePoints.size() << ",\"held\":" << held << ",\"heldDiffersFromOldWindows\":" << wrongHeld << ",\"windows\":[";
    first = true;
    for (const auto& [st, ws] : win) for (const auto& w : ws) { f << (first ? "" : ",") << "[" << st << "," << w.startTick << "," << w.endTick << "]"; first = false; }
    // bar by bar: the positioned marks partition; the pedals equal the old helper's windows for the same range
    int bars = 0, parted = 0, notInWhole = 0, pedalRangeDiffs = 0, positioned = 0;
    const auto spanned = [](const nm::NotatedMark& m) { return m.kind == nm::NotatedMarkKind::Pedal || (m.kind == nm::NotatedMarkKind::Tempo && m.endTick != m.tick); };
    for (const auto& m : all.marks) positioned += !spanned(m);
    for (const mu::engraving::Measure* m = sc->firstMeasure(); m; m = m->nextMeasure()) {
        const int a = m->tick().ticks(), b = m->endTick().ticks();
        const nm::NotatedMarks part = nm::readNotatedMarks(sc, a, b);
        ++bars;
        std::multiset<std::vector<int>> pn, po;
        for (const auto& x : part.marks) {
            parted += !spanned(x);
            notInWhole += std::count(all.marks.begin(), all.marks.end(), x) != 1;
            if (x.kind == nm::NotatedMarkKind::Pedal && x.pedal == nm::PedalKind::Damper && x.endTick > x.tick) pn.insert({ x.staff, x.tick, x.endTick });
        }
        for (const auto& [st, ws] : shv::buildPedalWindowIndex(sc, a, b, {}, yes)) for (const auto& w : ws) po.insert({ int(st), w.startTick, w.endTick });
        pedalRangeDiffs += pn != po;
    }
    f << "],\"bars\":" << bars << ",\"positioned\":" << positioned << ",\"partedTotal\":" << parted << ",\"partNotOnceInWhole\":" << notInWhole
      << ",\"barsWithPedalDifference\":" << pedalRangeDiffs << "}\n";
}
