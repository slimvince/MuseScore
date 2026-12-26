"""usage: q_hook.py <worktree> add|remove   hooks q_driver.inc (beside this file) into a worktree's batch_analyze: --q-driver <score> <list> <out>. Never in a patch."""
import os, sys
wt, mode = sys.argv[1:]
assert "s/MS" not in wt.replace("\\", "/")
INC = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/") + "/q_driver.inc"
def edit(p, pairs):
    s = open(p, encoding="utf-8", newline="").read(); eol = "\r\n" if "\r\n" in s else "\n"
    for a, b in pairs:
        a, b = a.replace("\n", eol), b.replace("\n", eol)
        if mode == "remove": a, b = b, a
        assert s.count(a) == 1, (p, s.count(a), a); s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="").write(s)
MAIN = "int main(int argc, char* argv[])\n"
ARG = "    const QString arg1 = args.at(1);\n"
B = '''    if (args.value(1) == "--q-driver") {
        initModules();
        const int rc = qdrv::run(args.value(2).toStdString(), args.value(3).toStdString(), args.value(4).toStdString());
        ::TerminateProcess(::GetCurrentProcess(), static_cast<unsigned int>(rc));
    }
'''
edit(wt + "/tools/batch_analyze.cpp", [(MAIN, '#include "%s"\n' % INC + MAIN), (ARG, B + ARG)])
L = "    iex_musicxml        # importMusicXml(), MusicXmlModule\n"
edit(wt + "/tools/CMakeLists.txt", [(L, L + "    composing           # piece Q's driver\n")])
print("ok", mode)
