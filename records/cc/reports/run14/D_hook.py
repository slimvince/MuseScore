"""usage: hook.py <worktree> add|remove   run 13's temporary driver in batch_analyze (never in a patch, never in the main tree)"""
import sys
wt,mode=sys.argv[1:]
assert "w14" in wt
INC="C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/D/p_driver.inc"
def edit(p,pairs):
    s=open(p,encoding="utf-8",newline="").read(); eol="\r\n" if "\r\n" in s else "\n"
    for a,b in pairs:
        a,b=a.replace("\n",eol),b.replace("\n",eol)
        if mode=="remove": a,b=b,a
        elif b in s: print("already there"); continue
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,"w",encoding="utf-8",newline="").write(s)
MAIN="int main(int argc, char* argv[])\n"
ARG="    const QString arg1 = args.at(1);\n"
B='''    if (args.value(1) == "--p-driver") {
        initModules();
        wdrv::registerConfiguration();
        const int rc = args.value(2) == "clicks" ? wdrv::clicks(args.value(3).toStdString(), args.value(4).toStdString())
                                                  : wdrv::run(args.value(3).toStdString(), args.value(4).toStdString());
        ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(rc));
    }
'''
edit(wt+"/tools/batch_analyze.cpp",[(MAIN,'#include "%s"\n'%INC+MAIN),(ARG,B+ARG)])
L="    iex_musicxml        # importMusicXml(), MusicXmlModule\n"
edit(wt+"/tools/CMakeLists.txt",[(L,L+"    composing           # run 14 driver\n    notation            # run 14 driver\n")])
print("ok",mode)
