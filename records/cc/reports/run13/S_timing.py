"""timing.py - piece S, item 7: the status bar's first click, before (start state) and after. The SESSION runs it, alone.
usage: timing.py run [--no-mass-before] [<ids, comma separated>]   resumes: complete scores are skipped
       timing.py table                                             -> S/timing/table.md, table.json
Run 12's D method (its timing.py): harmonicAnnotation on the middle note of the score, cold, 3 times, one process a score and
state, one at a time; scores loaded before the clock starts. The Mass before is 1 call (one was 943 s in run 12's D, 3 would be
about 48 minutes); --no-mass-before leaves it out. Before and after alternate score by score.
Programs: S/bin/s_timing_before.exe (the start state 389a8fd3d5) and s_timing_after.exe (plus S-1.patch), each with the
uncommitted scratch test S/s_timing_tests.cpp. The settings A, 1 bar, E1, limit 16 are set in the test; no settings file is written."""
import datetime, json, os, re, shutil, statistics as st, subprocess, sys, time
SP = "C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad/S"
T, R = os.environ.get("S_TIMING_OUT", SP + "/timing"), "C:/s/MS/"
D = R + "tools/dcml/"
JOBS = [("snapshot", i, D + p) for i, p in [
    ("bach_chorale_001", "bach_chorales/MS3/001 Aus meines Herzens Grunde.mscx"),
    ("bach_chorale_003", "bach_chorales/MS3/003 Ach Gott, vom Himmel sieh darein.mscx"),
    ("bach_bwv806_prelude", "bach_en_fr_suites/MS3/BWV806_01_Prelude.mscx"),
    ("bach_bwv806_gigue", "bach_en_fr_suites/MS3/BWV806_10_Gigue.mscx"),
    ("mozart_k279_1", "mozart_piano_sonatas/MS3/K279-1.mscx"),
    ("mozart_k280_1", "mozart_piano_sonatas/MS3/K280-1.mscx"),
    ("chopin_bi105_op30_1", "chopin_mazurkas/MS3/BI105-1op30-1.mscx"),
    ("chopin_bi105_op30_2", "chopin_mazurkas/MS3/BI105-2op30-2.mscx"),
    ("corelli_op01n08a", "corelli/MS3/op01n08a.mscx"),
    ("schumann_kinderszenen_n01", "schumann_kinderszenen/MS3/n01.mscx"),
    ("bach_chorale_137", "bach_chorales/MS3/137 Du, o schönes Weltgebäude.mscx")]]
JOBS += [("DCML", i, D + p) for i, p in [
    ("bach_suites_BWV813_04_Air", "bach_en_fr_suites/MS3/BWV813_04_Air.mscx"), ("cpe_bach_wq56n01", "cpe_bach_keyboard/MS3/wq56n01.mscx"), ("dvorak_op08n04", "dvorak_silhouettes/MS3/op08n04.mscx")]]
JOBS += [("large", "bach_mass_bwv232_part1", R + "tools/extra scores/large/bach-mass-in-b-minor-bwv-232-part-1.mscz")]
STATES = ("before", "after")


def ps(c):
    return subprocess.run(["powershell.exe", "-NoProfile", "-Command", c], capture_output=True, text=True).stdout.strip()


def calls(kind, state):
    return 1 if kind == "large" and state == "before" else 3


def rows(state, i):
    f = f"{T}/{state}/{i}.tsv"
    return [l.split("\t", 4) for l in open(f, encoding="utf-8").read().splitlines()] if os.path.exists(f) else []


def full(kind, state, i):
    return [r[1] for r in rows(state, i)].count("firstClick") == calls(kind, state)


def run(args):
    skip = "--no-mass-before" in args
    only = {x for a in args if not a.startswith("--") for x in a.split(",")}
    bad = 0
    for kind, i, p in JOBS:
        if not p.isascii():               # getenv gives the test another encoding: read a copy with a plain name
            os.makedirs(T + "/scores", exist_ok=True)
            p = shutil.copyfile(p, f"{T}/scores/{i}{os.path.splitext(p)[1]}")
        for state in STATES:
            if (only and i not in only) or full(kind, state, i) or (skip and kind == "large" and state == "before"):
                continue
            os.makedirs(f"{T}/{state}", exist_ok=True)
            f = f"{T}/{state}/{i}.tsv"
            if os.path.exists(f):
                os.remove(f)
            alive = ps("(Get-Process batch_analyze,*_tests*,s_timing*,ninja,cl,link -ErrorAction SilentlyContinue | ForEach-Object { \"$($_.Id) $($_.Path)\" }) -join '; '")
            cpu = ps("[int](Get-CimInstance Win32_Processor | Measure-Object LoadPercentage -Average).Average")
            env = dict(os.environ, D_ID=i, D_PATH=p, D_CALLS=str(calls(kind, state)), D_OUT=f, QT_QPA_PLATFORM="offscreen")
            t = time.time()
            with open(f"{T}/{state}/{i}.log", "w") as g:
                rc = subprocess.run([f"{SP}/bin/s_timing_{state}.exe", "--gtest_also_run_disabled_tests", "--gtest_filter=SScratch.DISABLED_Click"], env=env, stdout=g, stderr=g, cwd=T).returncode
            ok = rc == 0 and full(kind, state, i)
            bad += not ok
            with open(T + "/log.tsv", "a", encoding="utf-8", newline="\n") as g:
                g.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{state} {i}\texit {rc}\t{'complete' if ok else 'INCOMPLETE'}\t{time.time()-t:.0f} s\tcpu before {cpu} %\talive before [{alive}]\n")
            print(state, i, "exit", rc, "complete" if ok else "INCOMPLETE", f"{time.time()-t:.0f} s", flush=True)
    print("timing done, not complete:", bad)
    return 1 if bad else 0


def table():
    f = lambda v: f"{st.median(v):,.0f} ({min(v):,.0f} to {max(v):,.0f}; {len(v)})" if v else "not run"
    out = ["# S: the status bar's first click before and after (ms: median, range, calls)", "", "Generated by `timing.py table`.", "",
           "| kind | score | measures | before (whole score) | after (the passage) | passage requests, after | whole-score requests, after | text before | text after |", "|---|---|---|---|---|---|---|---|---|"]
    data = {}
    for kind, i, _ in JOBS:
        v, txt, req, meas = {}, {}, {}, "?"
        for s in STATES:
            r = rows(s, i)
            c = [x for x in r if x[1] == "firstClick"]
            v[s] = [float(x[3]) for x in c]
            txt[s] = "; ".join(sorted({x[4].split(" text=", 1)[1] for x in c})).replace("|", ";")
            req[s] = [sorted({int(re.search(k + r"=(\d+)", x[4]).group(1)) for x in c}) for k in ("passageRequests", "wholeScoreRequests")]
            meas = next((x[4].split("measures=")[1].split(" ")[0] for x in r if x[1] == "load"), meas)
        data[i] = dict(kind=kind, measures=meas, ms=v, text=txt, requests=req)
        out.append(f"| {kind} | {i} | {meas} | {f(v['before'])} | {f(v['after'])} | {req['after'][0]} | {req['after'][1]} | {txt['before']} | {txt['after']} |")
    log = [l.split("\t") for l in open(T + "/log.tsv", encoding="utf-8").read().splitlines()]
    out += ["", f"Processes: {len(log)}; not complete: {sum(l[3] != 'complete' for l in log)}; another analysis, test or build process alive before a start: {sum(l[6] != 'alive before []' for l in log)}; CPU load before each start: {', '.join(l[5].split()[2] for l in log)} %; {log[0][0]} to {log[-1][0]}."]
    open(T + "/table.md", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    json.dump(data, open(T + "/table.json", "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
    print("\n".join(out))


if __name__ == "__main__":
    if sys.argv[1] == "run":
        sys.exit(run(sys.argv[2:]))
    table()
