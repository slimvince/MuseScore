# mut.py add|remove|run : the mutants of the guard, switched by the environment variable G2M (never part of the patch)
import os,shutil,subprocess,sys
S="C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad/G2/"
A="C:/w13/G2/src/composing/analysis/"
F=["joint/jointfactadapter.cpp","joint/jointnotationproducer.cpp","joint/jointboundedspan.cpp","notemodel/note_model.cpp",
   "notemodel/notatedmarks.cpp","section/sectionrecordadapter.cpp"]
H='#ifndef G2M_\n#define G2M_\n#include <cstdlib>\nstatic int g2m() { const char* v = std::getenv("G2M"); return v ? std::atoi(v) : 0; }\n#endif\n'
def ed(path,pairs,head_before):
    b=open(A+path,"rb").read(); crlf=b"\r\n" in b; t=b.decode("utf-8").replace("\r\n","\n")
    for a,c in [(head_before,H+head_before)]+pairs:
        assert t.count(a)==1,(path,t.count(a),a[:80]); t=t.replace(a,c)
    open(A+path,"wb").write((t.replace("\n","\r\n") if crlf else t).encode("utf-8"))
def bak(f): return S+"bak/"+f.replace("/","_")
if sys.argv[1]=="add":
    os.makedirs(S+"bak",exist_ok=True)
    for f in F: shutil.copy2(A+f,bak(f))
    ed(F[0],[
     ("    AdapterFacts fx;\n    // meter / n_quarter","""    AdapterFacts fx;
    if (g2m() == 1) { for (const Measure* m = nm::firstMeasureOf(score); m; m = nm::measureAfter(m, nm::scoreEndTick(score))) {} }
    if (g2m() == 2) { const int e = nm::scoreEndTick(score); for (const Segment* s = nm::firstSegmentFrom(nm::firstMeasureOf(score), SegmentType::ChordRest, e); s; s = nm::segmentAfter(s, SegmentType::ChordRest, e)) {} }
    if (g2m() == 14) { for (int t = 0; t < nm::scoreEndTick(score); t += 1920) { nm::recordRead(nm::SharedRead::MeterChange, t); } }
    // meter / n_quarter"""),
     ("    modelStart = std::max(modelStart, std::min(readStart,","    if (g2m() == 6 && !fx.sounding.pedals.empty()) { modelStart = 0; }\n    if (g2m() != 5 && g2m() != 6)\n    modelStart = std::max(modelStart, std::min(readStart,"),
     ("nm::NoteModel::build(score, modelStart,","g2m() == 15 ? nm::NoteModel::build(score) : nm::NoteModel::build(score, modelStart,"),
     ("nm::SharedRead::SoundingOnset, e.onset)","nm::SharedRead::SoundingOnset, g2m() == 13 ? std::max(0, e.onset - 4 * 1920) : e.onset)"),
    ],"namespace mu::composing::analysis::joint {\n")
    ed(F[1],[("    const AdapterFacts fx = buildAdapterFacts(score, stem, span, excludeStaves);\n","""    const AdapterFacts fx = buildAdapterFacts(score, stem, span, excludeStaves);
    if (g2m() == 3) { for (int t = 0; t < nm::scoreEndTick(score); t += 1920) { nm::measureAt(score, t); } }
""")],"namespace mu::composing::analysis::joint {\n")
    ed(F[2],[("nm::NoteModel::build(m_score, start, end);","nm::NoteModel::build(m_score, start, g2m() == 10 ? end + 1920 : end);"),
     ("        return buildAdapterFacts(score, stem, AnalysisSpan::ticks(from, to), excludeStaves);","        return buildAdapterFacts(score, stem, AnalysisSpan::ticks(from, g2m() == 16 && from > 0 ? to + 1920 : to), excludeStaves);"),
    ],"namespace mu::composing::analysis::joint {\n")
    ed(F[3],[
     ("            recordRead(SharedRead::TieAhead, tick, n);\n        }\n    }\n","""            recordRead(SharedRead::TieAhead, tick, n);
        }
    }
    if ((g2m() == 7 || g2m() == 17) && mainChordOf(n)->tick().ticks() >= fromTick) {
        // reads on: 7, the note after the chain's last one; 17, another note at the chain's last tick
        const mu::engraving::Segment* s = mainChordOf(n)->segment();
        if (g2m() == 7) { s = s->next1 (mu::engraving::SegmentType::ChordRest); }
        for (std::size_t t = 0; s && t < s->elist().size(); ++t) {
            const mu::engraving::ChordRest* cr = s->cr(t);
            if (cr && cr->isChord() && toChord(cr)->notes().front() != n) {
                recordRead(SharedRead::TieAhead, s->tick().ticks(), toChord(cr)->notes().front());
                break;
            }
        }
    }
"""),
     ("        if (std::any_of(chainStarts.begin(), chainStarts.end(), [&]","        if (g2m() == 4) { recordRead(SharedRead::TieBack, main->measure()->prevMeasure ()->tick().ticks()); }\n        if (std::any_of(chainStarts.begin(), chainStarts.end(), [&]"),
    ],"namespace mu::composing::analysis::notemodel {\n")
    ed(F[4],[("            const int tick = spanner->tick().ticks();\n","            const int tick = spanner->tick().ticks();\n"),
     ("m_score->spannerMap().findOverlapping(m_start, m_end);","g2m() == 8 ? m_score->spannerMap().findOverlapping(0, 1000000) : m_score->spannerMap().findOverlapping(m_start, m_end);"),
    ],"namespace mu::composing::analysis::notemodel {\n")
    ed(F[5],[("    AnalyzedSection out;\n    out.startTick = from.ticks();\n","    AnalyzedSection out;\n    if (g2m() == 12) { notemodel::NoteModel::build(sc); }\n    out.startTick = from.ticks();\n")],
       "namespace mu::composing::analysis {\n")
elif sys.argv[1]=="remove":
    for f in F: shutil.copyfile(bak(f),A+f)   # new times, so that the build sees it
elif sys.argv[1]=="run":
    what={0:"none (the switch built in, not used)",1:"a walk of every measure, in scoreFactsOf, listed nowhere",2:"a walk of every segment, in scoreFactsOf, listed nowhere",
     3:"a measure lookup per bar of the score, in the producer, listed nowhere",4:"a note read before a tied chain's start",5:"the pedal followed back without the limit of 4 whole notes",
     6:"under a pedal, the notes from the score's start",7:"the note after a tied chain's last one read too",17:"a second note at a tied chain's last tick read too",
     8:"every line of the score read",10:"a growth by sounding-set changes: one measure too many",12:"the start commit's behavior: a whole-score note model for the regions' tones",
     13:"a sounding note's beat looked up 4 bars before it",14:"a time-signature entry read where there is none",15:"the start of run 11's behavior: the adapter builds the whole score's note model",
     16:"every growth step's facts one bar too wide"}
    from concurrent.futures import ThreadPoolExecutor
    def one(k):
        res=[]
        for prog,flt in (("composing","JointPassageGuard*"),("notation","NotationStatusBarPassage.EachStep*:*ImplodeSounding*")):
            e=dict(os.environ,G2M=str(k))
            r=subprocess.run([f"C:/b13/G2/{prog}_tests.exe","--gtest_filter="+flt],cwd="C:/b13/G2",env=e,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            x=r.stdout.decode("utf-8","replace"); L=x.splitlines()
            open(S+f"mutants/m{k:02d}_{prog}.txt","w",encoding="utf-8").write(x)
            failed=sorted({l.split("] ")[1].split(" (")[0].strip() for l in L if l.startswith("[  FAILED  ]") and "." in l})
            msg=next((l.strip() for i,l in enumerate(L) if ("outside bars" in l or "account for" in l)),"") or next((L[i]+" "+L[i+1].strip() for i in range(len(L)-1) if "error:" in L[i]),"")
            res.append((prog,r.returncode,failed,msg[:260]))
        return k,res
    os.makedirs(S+"mutants",exist_ok=True)
    out=[]
    with ThreadPoolExecutor(8) as ex:
        for k,res in ex.map(one,sorted(what)):
            out.append(f"== mutant {k}: {what[k]}")
            for prog,rc,failed,msg in res:
                out.append(f"   {prog}: exit {rc}, failed {len(failed)}: {', '.join(f.split('.')[1] for f in failed)}\n      first: {msg}")
    t="\n".join(out); open(S+"mutants/summary.txt","w",encoding="utf-8").write(t); print(t)
