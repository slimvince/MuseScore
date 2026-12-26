// Run 14, piece Q, item 5: for each named click, how the status bar's passage request grew (temporary; hooked into tools/batch_analyze.cpp by q_hook.py).
#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/composingmodule.h"
#include "composing/icomposinganalysisconfiguration.h"
#include "modularity/ioc.h"
#include "notation/internal/notationcomposingbridge.h"
#include <fstream>
#include <iostream>
#include <string>

namespace qdrv {
namespace jt = mu::composing::analysis::joint;

static const char* name(jt::BoundedSpanEnding e)
{
    switch (e) {
    case jt::BoundedSpanEnding::Settled: return "Settled";
    case jt::BoundedSpanEnding::WholeScore: return "WholeScore";
    case jt::BoundedSpanEnding::Limit: return "Limit";
    case jt::BoundedSpanEnding::EmptyStep: return "EmptyStep";
    case jt::BoundedSpanEnding::NoEvents: return "NoEvents";
    }
    return "?";
}

// one score. list lines: tick <tab> midi. The settings are the program's defaults, set here, so that no settings file counts.
static int run(const std::string& scorePath, const std::string& listPath, const std::string& outPath)
{
    static mu::composing::ComposingModule cm;
    cm.registerExports();
    cm.onInit(muse::IApplication::RunMode::GuiApp);
    auto c = muse::modularity::globalIoc()->resolve<mu::composing::IComposingAnalysisConfiguration>("batch_analyze");
    const jt::BoundedSpanSettings settings = jt::kPlaceholderBoundedSpanSettings;
    const bool same = c->boundedSpanStopTest() == settings.stopTest && c->boundedSpanStepBars() == settings.stepBars
                      && c->boundedSpanEmptyStep() == settings.emptyStep && c->boundedSpanLimitBars() == settings.limitBars
                      && c->useJointNotationRecord();
    std::ofstream o(outPath, std::ios::binary);
    o << "SETTINGS\t" << same << "\n";
    MasterScore* sc = loadScore(muse::io::path_t(QString::fromStdString(scorePath)));
    std::ifstream list(listPath);
    int tick = 0, midi = 0;
    while (sc && list >> tick >> midi) {
        // the click's note, found as the run's p_driver.inc finds it
        const Note* found = nullptr;
        const Segment* s = sc->tick2segment(Fraction::fromTicks(tick), true, SegmentType::ChordRest);
        for (track_idx_t tr = 0; s && s->tick().ticks() == tick && tr < sc->ntracks() && !found; ++tr) {
            const ChordRest* cr = s->cr(tr);
            if (!cr || !cr->isChord()) { continue; }
            for (const Note* n : toChord(cr)->notes()) { if (n->pitch() == midi) { found = n; break; } }
        }
        if (!found) { o << "CLICK\t" << tick << "\t" << midi << "\tNO NOTE\n"; continue; }
        // the request noteContextFromPassage makes (notationcomposingbridge.cpp); these notes are no grace notes
        const int end = tick + found->chord()->actualTicks().ticks();
        std::string steps;
        int selLo = 0, selHi = 0;
        const jt::BoundedSpanResult r = jt::produceBoundedNotationRecord(sc, std::string(), tick, end, settings, mu::notation::chordTrackExcludeStaves(sc),
            [&](const jt::BoundedSpanStep& st) {
            if (st.step == 0) { selLo = st.span.barLo; selHi = st.span.barHi; }
            std::string k = "-";
            for (const auto& g : st.reading) { if (g.startTick <= tick && tick < g.endTick) { k = g.key; } }
            steps += (steps.empty() ? "" : " ") + k;
        });
        const std::string shown = mu::notation::harmonicAnnotation(found);
        o << "CLICK\t" << tick << "\t" << midi << "\t" << (r.ok ? name(r.ending) : "FAILED " + r.error) << "\t" << r.lastStep << "\t" << r.answerStep << "\t" << selLo << "\t" << selHi
          << "\t" << r.span.barLo << "\t" << r.span.barHi << "\t" << r.span.reachesStart << "\t" << r.span.reachesEnd << "\t" << r.stopTestHeld << "\t" << steps << "\t"
          << found->chord()->isGrace() << "\t" << shown << "\n";
    }
    o << "END\n";
    delete sc;
    return 0;
}
} // namespace qdrv
