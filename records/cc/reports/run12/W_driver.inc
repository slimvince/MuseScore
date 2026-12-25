// W's measurement driver (temporary; not part of the patch): what analyzeSectionFromRecord returns and what the chord
// track writes, for whole-score and 4-bar requests, and per stretch the pitches under each cause toggled alone.
#include "engraving/dom/factory.h"
#include "engraving/dom/harmony.h"
#include "engraving/dom/stafftext.h"
#include "engraving/dom/rest.h"
#include "engraving/editing/undo.h"
#include "global/types/translatablestring.h"
#include "composing/analysis/section/sectionrecordadapter.h"
#include "notation/internal/notationimplodebridge.h"
#include <chrono>
#include <functional>

namespace wdrv {
namespace jt = mu::composing::analysis::joint;
namespace nmo = mu::composing::analysis::notemodel;
namespace eb = mu::composing::analysis::engravingbridge;

static staff_idx_t appendTrack(MasterScore* score)
{
    score->startCmd(muse::TranslatableString::untranslatable("w append"));
    const staff_idx_t treble = score->nstaves();
    for (const char16_t* name : { u"Chord Track Treble", u"Chord Track Bass" }) {
        Part* part = new Part(score);
        Instrument instrument;
        instrument.setTrackName(muse::String(name));
        part->setInstrument(instrument);
        score->appendPart(part);
        Staff* staff = Factory::createStaff(part);
        score->undoInsertStaff(staff, 0, true);
    }
    return treble;
}

using Tones = std::vector<ChordAnalysisTone>;
static std::string joined(const std::set<int>& s)
{
    std::string o;
    for (int p : s) { o += (o.empty() ? "" : ",") + std::to_string(p); }
    return o.empty() ? "-" : o;
}
static std::string pitches(const Tones& ts)
{
    std::set<int> s;
    for (const auto& t : ts) { s.insert(t.pitch); }
    return joined(s);
}
static std::string full(const Tones& ts)
{
    std::map<int, std::string> m;
    for (const auto& t : ts) {
        m[t.pitch] = std::to_string(t.pitch) + ":" + std::to_string(t.tpc) + ":" + (t.isBass ? "b" : "") + ":" + fmtDouble(t.weight, 6);
    }
    std::string o;
    for (const auto& kv : m) { o += (o.empty() ? "" : ",") + kv.second; }
    return o.empty() ? "-" : o;
}

struct Causes {
    const nmo::NoteModel& model;
    const std::set<size_t>& exclude;
    int pickupEnd;
    std::string plain(int a, int b, bool flags, bool upbeat) const
    {
        std::map<int, int> low;
        for (const nmo::NotatedNote& n : model.notatedNotes()) {
            if (n.isGrace || n.duration <= 0 || exclude.count(static_cast<size_t>(n.staff))) { continue; }
            if (flags && !(n.plays && n.visible && n.staffEligible)) { continue; }
            if (!upbeat && n.onset < pickupEnd) { continue; }
            if (n.onset >= b || n.onset + n.duration <= a) { continue; }
            const auto it = low.find(n.pitch % 12);
            if (it == low.end() || n.pitch < it->second) { low[n.pitch % 12] = n.pitch; }
        }
        std::set<int> s;
        for (const auto& kv : low) { s.insert(kv.second); }
        return joined(s);
    }
    // old | old without pedal tails | written notes: flags read, upbeat in | flags unread | upbeat out | both
    std::string all(int a, int b) const
    {
        analysis::ChordAnalyzerPreferences dry = analysis::kDefaultChordAnalyzerPreferences;
        dry.pedalTailWeightMultiplier = 0.0;
        return pitches(eb::weightedPcView(model, a, b, exclude)) + "|"
               + pitches(eb::weightedPcView(model, a, b, exclude, -1, false, dry)) + "|" + plain(a, b, true, true) + "|"
               + plain(a, b, false, true) + "|" + plain(a, b, true, false) + "|" + plain(a, b, false, false);
    }
};

static std::vector<int> stretches(const Score* sc, int a, int b, const std::set<size_t>& ex)
{
    std::vector<int> t { a };
    for (const Segment* s = sc->tick2segment(Fraction::fromTicks(a), true, SegmentType::ChordRest);
         s && s->tick().ticks() < b; s = s->next1(SegmentType::ChordRest)) {
        for (size_t si = 0; si < sc->nstaves(); ++si) {
            if (ex.count(si) || !eb::staffIsEligible(sc, si, s->tick())) { continue; }
            for (int v = 0; v < static_cast<int>(VOICES); ++v) {
                const ChordRest* cr = s->cr(static_cast<track_idx_t>(si) * VOICES + v);
                if (cr && cr->isChord() && !cr->isGrace() && s->tick().ticks() != t.back()) { t.push_back(s->tick().ticks()); }
            }
        }
    }
    t.push_back(b);
    return t;
}

static void dumpTrack(std::ostream& o, const Score* sc, staff_idx_t treble, const std::string& rq)
{
    for (const Segment* s = sc->firstSegment(SegmentType::ChordRest); s; s = s->next1(SegmentType::ChordRest)) {
        for (int k = 0; k < 2; ++k) {
            const track_idx_t tr = (treble + k) * VOICES;
            const ChordRest* cr = s->cr(tr);
            if (cr && cr->isChord()) {
                std::map<int, int> ps;
                for (const Note* n : toChord(cr)->notes()) { ps[n->pitch()] = n->tpc1(); }
                o << "NOTE\t" << rq << "\t" << k << "\t" << s->tick().ticks() << "\t" << cr->ticks().ticks() << "\t";
                bool f = true;
                for (const auto& kv : ps) { o << (f ? "" : ",") << kv.first << ":" << kv.second; f = false; }
                o << "\n";
            }
            for (const EngravingItem* e : s->annotations()) {
                if (e && e->track() == tr && (e->isHarmony() || e->isStaffText())) {
                    const std::string txt = e->isHarmony() ? toHarmony(e)->harmonyName().toStdString() + "/" + toHarmony(e)->plainText().toStdString()
                                            : toStaffText(e)->plainText().toStdString();
                    o << "TXT\t" << rq << "\t" << k << "\t" << s->tick().ticks() << "\t" << txt << "\n";
                }
            }
        }
    }
}

static int run(const std::string& listPath, const std::string& outDir)
{
    std::ifstream list(listPath);
    std::string line;
    while (std::getline(list, line)) {
        if (!line.empty() && line.back() == '\r') { line.pop_back(); }
        const size_t tab = line.find('\t');
        if (tab == std::string::npos) { continue; }
        const std::string id = line.substr(0, tab);
        const muse::io::path_t path(QString::fromStdString(line.substr(tab + 1)));
        const auto t0 = std::chrono::steady_clock::now();
        std::ofstream o(outDir + "/" + id + ".tsv", std::ios::binary);
        std::unique_ptr<jt::NotationRecordResult> whole;
        // request: whole score, or place p of 5; record: the whole score's or the passage's own; as written or close position
        for (int rq = 0; rq < 22; ++rq) {
            const bool collected = rq % 2 == 0;
            const int kind = rq / 2;                    // 0 whole; 1..5 passage of the whole record; 6..10 passage record
            MasterScore* sc = loadScore(path);
            if (!sc) { o << "ERR\tload\n"; std::cerr << id << ": load failed\n"; break; }
            const staff_idx_t treble = appendTrack(sc);
            const std::set<size_t> ex { static_cast<size_t>(treble), static_cast<size_t>(treble + 1) };
            std::vector<const Measure*> bars;
            for (const Measure* m = sc->firstMeasure(); m; m = m->nextMeasure()) { bars.push_back(m); }
            const Measure* first = bars.front();
            const int pickupEnd = first->ticks() < first->timesig() ? first->ticks().ticks() : 0;
            int a = 0, b = sc->endTick().ticks();
            if (kind > 0) {
                const int n = static_cast<int>(bars.size());
                const int lo = std::max(0, n - 4) * ((kind - 1) % 5) / 4;
                a = bars[static_cast<size_t>(lo)]->tick().ticks();
                b = bars[static_cast<size_t>(std::min(n, lo + 4) - 1)]->endTick().ticks();
            }
            if (!whole) {
                whole = std::make_unique<jt::NotationRecordResult>(jt::produceNotationRecord(sc, "", jt::AnalysisSpan::wholeScore(), ex));
                o << "PICKUP\t" << pickupEnd << "\n";
                for (size_t i = 0; i < bars.size(); ++i) {
                    o << "BAR\t" << i << "\t" << bars[i]->tick().ticks() << "\t" << 1920 / bars[i]->timesig().denominator() << "\n";
                }
            }
            jt::NotationRecordResult own;
            if (kind > 5) { own = jt::produceNotationRecord(sc, "", jt::AnalysisSpan::ticks(a, b), ex); }
            const jt::NotationRecordResult& rec = kind > 5 ? own : *whole;
            const std::string name = kind == 0 ? std::string("whole") : kind < 6 ? "p" + std::to_string(kind) : "s" + std::to_string(kind - 5);
            const std::string rname = name + (collected ? ".written" : ".close");
            o << "REQ\t" << rname << "\t" << a << "\t" << b << "\t" << (rec.ok ? "ok" : rec.error) << "\n";
            if (!rec.ok) { delete sc; continue; }
            const analysis::AnalyzedSection sec = analysis::analyzeSectionFromRecord(sc, Fraction::fromTicks(a), Fraction::fromTicks(b), ex, rec.record);
            if (collected) {
                const nmo::NoteModel model = nmo::NoteModel::build(sc);
                const Causes c { model, ex, pickupEnd };
                for (const auto& r : sec.regions) {
                    o << "REG\t" << name << "\t" << r.startTick << "\t" << r.endTick << "\t" << full(r.tones) << "\t" << r.keyAreaId
                      << "\t" << c.all(r.startTick, r.endTick) << "\n";
                }
                const std::vector<int> st = stretches(sc, a, b, ex);
                for (size_t i = 0; i + 1 < st.size(); ++i) {
                    o << "STR\t" << name << "\t" << st[i] << "\t" << st[i + 1] << "\t" << c.all(st[i], st[i + 1]) << "\n";
                }
            }
            if (!sec.regions.empty()) {
                const bool ok = mu::notation::emitImplodedChordTrack(sc, sec, Fraction::fromTicks(a), Fraction::fromTicks(b), treble, collected, &rec.record);
                o << "EMIT\t" << rname << "\t" << ok << "\n";
                dumpTrack(o, sc, treble, rname);
            }
            delete sc;
        }
        o << "END\n";
        std::cerr << id << " " << std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() << " s\n";
    }
    return 0;
}
} // namespace wdrv
