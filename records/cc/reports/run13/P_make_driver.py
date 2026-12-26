R="C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/W/w_driver.inc"
s=open(R,encoding="utf-8",newline="").read().replace("\r\n","\n")
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("// W's measurement driver (temporary; not part of the patch): what","// Run 13's measurement driver (temporary; never committed; from run 12's W driver): what")
rep('#include <chrono>\n','#include "composing/composingmodule.h"\n#include "composing/icomposinganalysisconfiguration.h"\n#include "modularity/ioc.h"\n#include "notation/internal/notationcomposingbridge.h"\n#include "engraving/dom/select.h"\n#include <chrono>\n')
rep('const muse::io::path_t path(QString::fromStdString(line.substr(tab + 1)));',
 'const size_t tab2 = line.find(\'\\t\', tab + 1);\n        const muse::io::path_t path(QString::fromStdString(line.substr(tab + 1, tab2 == std::string::npos ? tab2 : tab2 - tab - 1)));\n        const bool few = tab2 != std::string::npos && line.substr(tab2 + 1) == "few";')
rep('const int kind = rq / 2;                    // 0 whole; 1..5 passage of the whole record; 6..10 passage record\n',
 'const int kind = rq / 2;                    // 0 whole; 1..5 passage of the whole record; 6..10 passage record\n            if (few && kind != 0 && kind != 3 && kind != 8) { continue; }\n')
rep('''        o << "END\\n";
        std::cerr << id << " "''','''        whole.reset();
        annotations(o, path);
        o << "END\\n";
        std::cerr << id << " "''')
ANN=r'''
static void registerConfiguration()
{
    static mu::composing::ComposingModule cm;
    cm.registerExports();
    cm.onInit(muse::IApplication::RunMode::GuiApp);
}

static mu::composing::IComposingAnalysisConfiguration* conf()
{
    return muse::modularity::globalIoc()->resolve<mu::composing::IComposingAnalysisConfiguration>("batch_analyze").get();
}

// the written annotations (chord symbols, numerals, Nashville numbers, texts): the whole score and bars of place 3 of 5
static void annotations(std::ostream& o, const muse::io::path_t& path)
{
    for (int k = 0; k < 2; ++k) {
        MasterScore* sc = loadScore(path);
        std::vector<const Measure*> bars;
        for (const Measure* m = sc->firstMeasure(); m; m = m->nextMeasure()) { bars.push_back(m); }
        const int n = static_cast<int>(bars.size());
        const int lo = k ? std::max(0, n - 4) / 2 : 0;
        const int hi = k ? std::min(n, lo + 4) : n;
        Segment* a = sc->tick2segment(bars[static_cast<size_t>(lo)]->tick(), true, SegmentType::ChordRest);
        Segment* b = hi < n ? sc->tick2segment(bars[static_cast<size_t>(hi)]->tick(), true, SegmentType::ChordRest) : nullptr;
        sc->selection().setRange(a, b, 0, sc->nstaves());
        mu::notation::addHarmonicAnnotationsToSelection(sc, true, true, true);
        const char* rq = k ? "passage" : "whole";
        size_t count = 0;
        for (const Segment* s = sc->firstSegment(SegmentType::ChordRest); s; s = s->next1(SegmentType::ChordRest)) {
            std::vector<std::string> lines;
            for (const EngravingItem* e : s->annotations()) {
                if (!e || !(e->isHarmony() || e->isStaffText())) { continue; }
                const std::string txt = e->isHarmony()
                    ? "H" + std::to_string(static_cast<int>(toHarmony(e)->harmonyType())) + "/" + toHarmony(e)->harmonyName().toStdString()
                      + "/" + toHarmony(e)->plainText().toStdString()
                    : "T/" + toStaffText(e)->plainText().toStdString();
                lines.push_back(std::to_string(e->track()) + "\t" + txt);
            }
            for (const std::string& l : lines) { o << "ANN\t" << rq << "\t" << s->tick().ticks() << "\t" << l << "\n"; ++count; }
        }
        o << "ANNCOUNT\t" << rq << "\t" << count << "\n";
        delete sc;
    }
}

// the status bar's text for each clicked note. list line: id <tab> score path <tab> file of "tick midi" lines
static int clicks(const std::string& listPath, const std::string& outDir)
{
    auto* c = conf();
    std::ifstream list(listPath);
    std::string line;
    while (std::getline(list, line)) {
        if (!line.empty() && line.back() == '\r') { line.pop_back(); }
        const size_t t1 = line.find('\t'), t2 = line.find('\t', t1 + 1);
        if (t1 == std::string::npos || t2 == std::string::npos) { continue; }
        const std::string id = line.substr(0, t1);
        std::ofstream o(outDir + "/" + id + ".tsv", std::ios::binary);
        MasterScore* sc = loadScore(muse::io::path_t(QString::fromStdString(line.substr(t1 + 1, t2 - t1 - 1))));
        if (!sc) { o << "ERR\tload\n"; continue; }
        std::ifstream cf(line.substr(t2 + 1));
        int tick = 0, midi = 0;
        while (cf >> tick >> midi) {
            const Note* found = nullptr;
            const Segment* s = sc->tick2segment(Fraction::fromTicks(tick), true, SegmentType::ChordRest);
            for (track_idx_t tr = 0; s && s->tick().ticks() == tick && tr < sc->ntracks() && !found; ++tr) {
                const ChordRest* cr = s->cr(tr);
                if (!cr || !cr->isChord()) { continue; }
                for (const Note* n : toChord(cr)->notes()) { if (n->pitch() == midi) { found = n; break; } }
            }
            if (!found) { o << "CLICK\t" << tick << "\t" << midi << "\tNO NOTE\n"; continue; }
            const auto t0 = std::chrono::steady_clock::now();
            const std::string shown = mu::notation::harmonicAnnotation(found);      // the settings a new user has
            const double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
            c->setAnalyzeForChordFunction(true);
            c->setShowRomanNumeralsInStatusBar(true);
            const std::string all = mu::notation::harmonicAnnotation(found);        // the numerals too
            c->setAnalyzeForChordFunction(false);
            c->setShowRomanNumeralsInStatusBar(false);
            o << "CLICK\t" << tick << "\t" << midi << "\t" << shown << "\t" << all << "\n";
            std::cerr << "MS\t" << id << "\t" << tick << "\t" << midi << "\t" << ms << "\n";
        }
        o << "END\n";
        delete sc;
    }
    return 0;
}

static int run('''
rep("\nstatic int run(",ANN)
open("p_driver.inc","w",encoding="utf-8",newline="\n").write(s)
