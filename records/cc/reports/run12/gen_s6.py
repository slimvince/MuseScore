"""The list of run 12's whole-score runs (rule 7), from the logs. Writes act9/S6_whole_score_runs.tsv and prints totals per group."""
import collections, glob, os, re
S = "C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad"
R = lambda p: open(f"{S}/{p}", encoding="utf-8", errors="replace").read()
out = []
add = lambda *a: out.append([str(x) for x in a])
for f, tag in [("G0/act2_times.md", "act 2")] + [(f"act4/{c}/times.md", f"act 4, {c}") for c in ("W-1", "T-1", "T-2", "R-1_invalid_build_failed", "R-1")]:
    for l in R(f).splitlines():
        c = [x.strip() for x in l.strip("| \n").split(" | ")]
        if "run_bach_preset" in l:
            add(tag, "corpus pass", c[0], 352, c[2], "one line per pass")
for m in re.finditer(r"dump (\d) exit:0 wall (\d+) s", R("G0/act2_times.md")):
    add("act 2", "old analysis's dump", f"dump {m[1]}", 20, m[2], "the 20 chorales, 4 processes")
for c in ("W-1", "T-1", "T-2", "R-1_invalid_build_failed", "R-1"):
    m = re.search(r"wall ([\d.]+) s", R(f"act4/{c}/dump.log"))
    add(f"act 4, {c}", "old analysis's dump", "dump", 20, m[1] if m else "about 30, from the session's log", "the 20 chorales")
add("W", "chord-track driver, whole and 4-bar requests", "code before", 38, 946, "W's report; one process, shared computer")
add("W", "chord-track driver, whole and 4-bar requests", "code after", 38, 869, "W's report; one process, shared computer")
add("W", "joint output, neutrality", "W-1 and W-1+W-2", 40, "not logged", "the 20 chorales twice")
add("T", "joint and old outputs and dumps, neutrality", "T-1 and T-2", 160, "not logged", "the 20 chorales, 4 comparisons for each patch")
for w, n in ((149.7, "scores not laid out"), (207.1, "scores laid out"), (146.1, "an earlier run")):
    add("R", "marks of the whole score, old and new reader, no decode", n, 43, w, "R's report")
add("D", "whole-score record, chorales", "assembly_pass", 352, "about 3300", "D's report; one process, under load")
for l in R("D/large/log.tsv").splitlines():
    c = l.split("\t")
    if len(c) > 2:
        add("D", "whole-score record, large scores", c[0], 1, c[2].split()[0], f"{c[1]}, under load")
add("D", "hidden-part trial", "3 with the switch on, 3 off", 6, "not logged", "several requests in each")
add("D", "selection counts", "the fixture and chorale 001", 2, "not logged", "")
add("D", "trial of the timing script", "timing_smoke", 1, "not logged", "under load, not a timing")
for f in sorted(glob.glob(f"{S}/D/timing/*.tsv")):
    if f.endswith("log.tsv"): continue
    for l in open(f, encoding="utf-8").read().splitlines():
        c = l.split("\t")
        if c[1] in ("produce", "firstClickSwitchOn", "firstClickSwitchOff"):
            add("D's timing", {"produce": "whole-score record", "firstClickSwitchOn": "first click, present analysis", "firstClickSwitchOff": "first click, old analysis (its window)"}[c[1]], f"{c[0]} {c[2]}", 1, f"{float(c[3])/1000:.2f}", "")
with open(f"{S}/act9/S6_whole_score_runs.tsv", "w", encoding="utf-8", newline="\n") as f:
    f.write("group\tkind\twhat\tscores\twall_s\tnote\n" + "".join("\t".join(r) + "\n" for r in out))
tot = collections.OrderedDict()
for g, k, w, n, t, _ in out:
    e = tot.setdefault((g, k), [0, 0, 0.0, 0]); e[0] += 1; e[1] += int(n)
    try: e[2] += float(t)
    except ValueError: e[3] += 1
print("| group | what | lines | scores | logged wall, s | lines with no logged time |\n|---|---|---|---|---|---|")
for (g, k), e in tot.items(): print(f"| {g} | {k} | {e[0]} | {e[1]} | {e[2]:,.0f} | {e[3]} |")
