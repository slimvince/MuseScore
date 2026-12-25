"""The list of run 11's whole-score runs (rule 11), from the logs. Writes act9/S6_whole_score_runs.tsv and prints totals per group."""
import json, re, pickle, collections
S = "C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad"
R = lambda p: open(f"{S}/{p}", encoding="utf-8", errors="replace").read()
out = []
add = lambda *a: out.append([str(x) for x in a])
for f, tag in [("G0/act2_times.md", "act 2")] + [(f"act4/{c}/times.md", f"act 4, {c}") for c in ("P0", "P1", "O1", "Z1", "K1")]:
    for l in R(f).splitlines():
        c = [x.strip() for x in l.strip("| \n").split(" | ")]
        if "run_bach_preset" in l:
            add(tag, "corpus pass", c[0], 705, c[2], "one line per pass, about 352 scores in it")
for l in R("G0/act2_times.md").splitlines():
    for m in re.finditer(r"dump (\d) exit:0 wall (\d+) s", l):
        add("act 2", "legacy dump", f"dump {m[1]}", 20, m[2], "20 chorales")
for c in ("P0", "P1", "O1", "Z1", "K1"):
    add(f"act 4, {c}", "legacy dump", "dump", 20, re.search(r"wall ([\d.]+) s", R(f"act4/{c}/dump.log"))[1], "20 chorales, 5 processes")
for l in R("Ucheck/log.tsv").splitlines():
    p, n, s, rc, t = l.split("\t")
    add("U's reading check", "whole-score decode", f"{p} {n} {s}", 1, t, f"exit {rc}")
for l in R("M/whole_score_runs.tsv").splitlines()[1:]:
    c = l.split("\t")
    add("M's reference", "whole-score decode", f"{c[0]} {c[1]}", 1, c[5], f"exit {c[2]}")
add("M's establishment", "whole-score decode", "the reference check, est/prove_refs.txt", 24, "not logged", "")
for pop in ("i", "ii", "iii"):
    for k, v in pickle.load(open(f"{S}/M/facts/{pop}.pkl", "rb")).items():
        add("M's click draw", "whole-score facts, no decode", f"{pop} {k}", 1, f"{v['wall']:.1f}", "")
m = json.loads(re.search(r"whole-score runs \(wall s\): (\[.*\])", R("P/parity.txt"))[1])
for a, b, t in m:
    add("P's parity", "whole-score facts and span reads", f"{a} {b}", 1, t, "")
add("P's parity", "the same", "the control and the session's re-run, 78 each", 156, "last line of P_parity_control.txt; the re-run not logged per run", "")
add("P's neutrality", "whole-score outputs", "P-0 160, P-1 160, allfacts 78", 398, "not logged", "P_findings.md section 5")
add("Z's neutrality", "whole-score decode", "neutral 8, neutral7 20", 28, "not logged", "joint and legacy outputs, base and new")
add("V2's comparison", "whole-score facts, growth steps cut from them", "Grieg op. 43 no. 5, HEAD", 1, 55.2, "")
add("V2's comparison", "whole-score facts, growth steps cut from them", "Grieg op. 43 no. 5, M's build", 1, 56.6, "")
add("V2's comparison", "whole-score facts, growth steps cut from them", "Grieg op. 65 no. 6, HEAD", 1, 72.6, "")
add("V2's comparison", "whole-score facts, growth steps cut from them", "Grieg op. 65 no. 6, M's build", 1, 80.0, "")
add("V2's comparison", "whole-score facts, growth steps cut from them", "BWV 809 Prelude, HEAD", 1, 168.8, "")
add("V2's comparison", "whole-score facts, growth steps cut from them", "BWV 809 Prelude, M's build", 1, 180.1, "")
add("Z's real scores", "whole-score facts, no decode", "sizes 8, sizes7 8", 16, "not logged", "found by V1")
add("M's trials", "whole-score facts, no decode", "facts_try", 2, "not logged", "found by V1")
add("M's independent reader", "the score's notes read from the file, no analysis", "925 pieces and the 20 step-0 clicks' scores", 945, "not logged", "M's brief item 7; found by V1")
add("U's trial", "whole-score decode", "beethoven n07op59-1_02, before the logged queue", 1, "not logged", "found by V1")
for l in R("M/act7/log.tsv").splitlines():
    c = l.split("\t")
    if c[1].endswith(("__whole.ours.json", "__load.jsonl")):
        add("act 7", "whole-score decode" if "whole" in c[1] else "score load and facts", c[1], 1, f"{int(c[3]) / 1000:.1f}", f"exit {c[2]}")
open(f"{S}/act9/S6_whole_score_runs.tsv", "w", encoding="utf-8", newline="\n").write("\n".join("\t".join(r) for r in [["who", "kind", "what", "outputs or scores", "wall s", "note"]] + out) + "\n")
g = collections.OrderedDict()
for r in out:
    k = (r[0], r[1]); a = g.setdefault(k, [0, 0, 0.0, 0]); a[0] += 1; a[1] += int(r[3])
    try: a[2] += float(r[4])
    except ValueError: a[3] += 1
print("| who | kind | lines | outputs or scores | wall hours, summed |\n|---|---|---|---|---|")
for k, a in g.items():
    print(f"| {k[0]} | {k[1]} | {a[0]} | {a[1]} | {'not logged' if a[3] == a[0] else format(a[2] / 3600, '.2f') + (' (' + str(a[3]) + ' line not logged)' if a[3] else '')} |")
