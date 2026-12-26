"""answers.py - piece S, item 6: the status bar's text on run 11's clicks before (the whole score) and after (the passage).
usage: answers.py <before dir> <after dir> <out prefix> [procs]     -> <out prefix>.json, .md, .differ.tsv
Texts: S/P/drive.py --clicks (one line a click). Graders: run 11's, unchanged (records/cc/reports/run11/M_scripts), modules from C:/w13/S/tools.
Text graded: the root of the first chord shown and the key shown, at the click's tick (one tick: right, wrong or not graded) and
over the clicked note's range (run 11's measure of ticks). Numerals: the text's are written in another notation than the graders
read, so they come from run 11's stored readings, joined on the click, and only where root and key are the text's.
Intervals: 95 %, percentile, 2,000 resamplings of pieces, seed 20261224."""
import json, os, re, sys
from collections import Counter
from multiprocessing import Pool
os.environ["M_GRADER_TOOLS"] = "C:/w13/S/tools"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import SEED, load, populations
from evaluate import evaluate
from grading import Grader
from resample import Pieces
SP = "C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad"
DATA = "C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/M/data"
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def parse(t):
    """-> dict(root, key (tonic pc, major), first (the first chord's name), core (first chord and key))"""
    m = re.match(r"Chord: ([A-G])(##|bb|#|b)?(\S*)", t)
    root = (PC[m[1]] + {"#": 1, "##": 2, "b": -1, "bb": -2, None: 0}[m[2]]) % 12 if m else None
    k = re.search(r"key: ([A-G])([#b]*) (\w+)", t)
    key = ((PC[k[1]] + k[2].count("#") - k[2].count("b")) % 12, k[3] == "maj") if k else None
    name = (m[1] + (m[2] or "") + m[3]) if m else None
    return dict(chord=t.startswith("Chord:"), root=root, key=key, keytext=(k[1] + k[2] + k[3]) if k else None, first=name, core=(name, key))


def texts(d, i):
    out = [l.split("\t") for l in open(f"{d}/{i}.tsv", encoding="utf-8", errors="replace").read().split("\n")]
    assert out[-2] == ["END"], (d, i)
    return [(int(x[1]), int(x[2]), x[3], x[4] if len(x) > 4 else None) for x in out if x[0] == "CLICK"]


def one(job):
    i, pop, piece, before, after, clicks, stored = job
    G = Grader(pop, piece) if pop != "iii" else None
    rows = []
    B, A = texts(before, i), texts(after, i)
    assert [x[:2] for x in B] == [x[:2] for x in A] == [tuple(c[2:4]) for c in clicks], (i, len(B), len(A), len(clicks))
    for x, y, (n, end, tick, midi) in zip(B, A, clicks):
        if x[2].startswith("NO NOTE") and y[2].startswith("NO NOTE"):
            continue                        # the driver found no note there, before or after: nothing was asked
        r = dict(pop=pop, piece=piece["id"], click=n, tick=tick, midi=midi, len=end - tick, side={})
        for s, z in (("before", x), ("after", y)):
            q = parse(z[2])
            q.update(text=z[2], full=z[3])
            if G and q["chord"]:
                f = lambda b: G.regions([dict(startTick=tick, endTick=end, rootPitchClass=-1 if q["root"] is None else q["root"],
                                              quality="Major", romanNumeral="", key=q["keytext"])], tick, b)
                q["at"], q["over"] = f(tick + 1), f(end)
            r["side"][s] = q
        c = stored.get(n)
        r["stored"] = {}
        if c:
            run = c["runs"].get("bar1")
            e = evaluate(run, "A", "E1", 16) if run and run["steps"] else None
            rd = {"before": c["ref"], "after": run["steps"][e["ans"]]["reading"] if e and e["ans"] is not None else None}
            gr = {"before": c["gref"], "after": c["g"].get(("bar1", e["ans"])) if rd["after"] else None}
            for s in rd:
                h = next((v for v in rd[s] or () if v[0] <= tick < v[1]), None)
                r["stored"][s] = dict(root=h[5], key=(h[2], h[3]), g=gr[s]) if h else None
        rows.append(r)
    return rows


if __name__ == "__main__":
    before, after, out = sys.argv[1:4]
    ids = json.load(open(SP + "/P/clicks/ids.json", encoding="utf-8"))
    C = json.load(open("C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/M/M_clicks.json", encoding="utf-8"))["clicks"]
    pops = {k: {p["id"]: p for p in v} for k, v in populations().items()}
    st = {}
    for p in ("i", "ii", "iii"):
        for c in load(f"{DATA}/{p}.pkl"):
            st.setdefault((p, c["piece"]), {})[c["click"]] = c
    jobs, no = [], []
    for i, (p, x) in ids.items():
        if not (os.path.exists(f"{before}/{i}.tsv") and os.path.exists(f"{after}/{i}.tsv")):
            no.append(i); continue
        want = [tuple(map(int, l.split())) for l in open(f"{SP}/P/clicks/{i}.txt") if l.strip()]
        cl = []
        for t, m in want:
            c = next(c for c in C[p][x] if c["start"] == t and c["midi"] == m and c["index"] not in {q[0] for q in cl})
            cl.append((c["index"], c["end"], t, m))
        jobs.append((i, p, pops[p][x], before, after, cl, st.get((p, x), {})))
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as P:
        R = [r for x in P.imap(one, jobs, chunksize=4) for r in x]
    res = dict(_about=__doc__, files_missing=no)
    md = ["# S, item 6: the status bar's text before and after", "", "Generated by `answers.py`; intervals 95 %%, 2,000 resamplings of pieces, seed %d." % SEED, ""]
    diff = open(out + ".differ.tsv", "w", encoding="utf-8", newline="\n")
    diff.write("pop\tpiece\tclick\ttick\tmidi\twhat\tbefore\tafter\n")
    for p in ("i", "ii", "iii"):
        rows = [r for r in R if r["pop"] == p]
        if not rows:
            continue
        P = Pieces({r["piece"] for r in rows}, SEED)
        o = res[p] = dict(pieces=len(P.ids), clicks=len(rows))
        b, a = (lambda r: r["side"]["before"]), (lambda r: r["side"]["after"])
        def share(name, pred, of=lambda r: True):
            n, d = P.sums((r["piece"], 1) for r in rows if of(r) and pred(r)), P.sums((r["piece"], 1) for r in rows if of(r))
            o[name] = dict(count=int(n.sum()), of=int(d.sum()), share=P.ratio(n, d)[0])
        both = lambda r: b(r)["chord"] and a(r)["chord"]
        share("no chord shown before", lambda r: not b(r)["chord"])
        share("no chord shown after", lambda r: not a(r)["chord"])
        share("a chord before, none after", lambda r: b(r)["chord"] and not a(r)["chord"])
        share("a chord after, none before", lambda r: a(r)["chord"] and not b(r)["chord"])
        share("text changed (scores included)", lambda r: b(r)["text"] != a(r)["text"])
        share("first chord or key changed, of all clicks", lambda r: b(r)["core"] != a(r)["core"])
        share("first chord or key changed, of clicks with a chord in both", lambda r: b(r)["core"] != a(r)["core"], both)
        share("first chord changed, of clicks with a chord in both", lambda r: b(r)["first"] != a(r)["first"], both)
        share("root changed, of clicks with a chord in both", lambda r: b(r)["root"] != a(r)["root"], both)
        share("key changed, of clicks with a chord in both", lambda r: b(r)["key"] != a(r)["key"], both)
        num = lambda t: re.sub(r" \(-?[\d.]+\)", "", t or "")
        share("text with numerals changed, scores left out, of clicks with a chord in both", lambda r: num(b(r)["full"]) != num(a(r)["full"]), both)
        for s in ("before", "after"):
            share(f"root and key of the text equal run 11's stored reading, {s}", lambda r: (r["side"][s]["root"], r["side"][s]["key"]) == (r["stored"][s]["root"], r["stored"][s]["key"]),
                  lambda r: r["stored"].get(s) and r["side"][s]["chord"])
        if p != "iii":
            for col, (x, y) in (("root", (0, 1)), ("local key", (4, 5))):
                for w, what in (("at", "at the click's tick"), ("over", "over the note's ticks")):
                    ok = [r for r in rows if both(r) and sum(b(r)[w][j] for j in (x, y)) and sum(a(r)[w][j] for j in (x, y))]
                    q = {}
                    for s in ("before", "after"):
                        g = lambda r: r["side"][s][w]
                        q[s] = (P.sums((r["piece"], g(r)[x]) for r in ok), P.sums((r["piece"], g(r)[x] + g(r)[y]) for r in ok))
                    o[f"{col}, {what}"] = dict(clicks=len(ok), before=P.ratio(*q["before"])[0], after=P.ratio(*q["after"])[0], difference=P.diff(q["after"], q["before"]),
                                               right_to_wrong=sum(b(r)[w][y] == 0 and a(r)[w][y] > 0 for r in ok), wrong_to_right=sum(b(r)[w][y] > 0 and a(r)[w][y] == 0 for r in ok))
                only = [r for r in rows if a(r)["chord"] and not b(r)["chord"] and a(r)["at"][x] + a(r)["at"][y]]
                o[f"{col}, at the click's tick, clicks with a chord only after"] = dict(clicks=len(only), after=P.ratio(P.sums((r["piece"], a(r)["at"][x]) for r in only), P.sums((r["piece"], 1) for r in only))[0])
            ok = []
            for r in rows:
                h = r["stored"]
                if all(h.get(s) and h[s]["g"] and h[s]["g"][2] + h[s]["g"][3] and (r["side"][s]["root"], r["side"][s]["key"]) == (h[s]["root"], h[s]["key"]) for s in ("before", "after")):
                    ok.append(r)
            q = {s: (P.sums((r["piece"], r["stored"][s]["g"][2]) for r in ok), P.sums((r["piece"], sum(r["stored"][s]["g"][2:4])) for r in ok)) for s in ("before", "after")}
            o["numeral, from run 11's stored readings, over the note's ticks"] = dict(clicks=len(ok), before=P.ratio(*q["before"])[0], after=P.ratio(*q["after"])[0], difference=P.diff(q["after"], q["before"]))
        md += [f"## Population ({p}): {o['pieces']} pieces, {o['clicks']} clicks", ""]
        pc = lambda v: "none" if not v or v[0] is None else f"{100*v[0]:.2f} [{100*v[1]:.2f}, {100*v[2]:.2f}]"
        for k, v in o.items():
            if isinstance(v, dict):
                md.append(f"- {k}: " + (f"{v['count']} of {v['of']}, {pc(v['share'])} %" if "share" in v else ", ".join(f"{m.replace('_', ' ')} {pc(n) if isinstance(n, list) else n}" for m, n in v.items())))
        md.append("")
        for r in rows:
            x, y = b(r), a(r)
            if x["core"] != y["core"]:
                what = "a chord only after" if y["chord"] and not x["chord"] else "a chord only before" if x["chord"] and not y["chord"] else "chord and key" if x["first"] != y["first"] and x["key"] != y["key"] else "chord" if x["first"] != y["first"] else "key"
                diff.write("\t".join(map(str, (p, r["piece"], r["click"], r["tick"], r["midi"], what, x["full"], y["full"]))) + "\n")
    if no:
        md.append(f"Files missing in one of the two folders: {len(no)}")
    open(out + ".md", "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n")
    json.dump(res, open(out + ".json", "w", encoding="utf-8", newline="\n"), indent=1)
    print("\n".join(md))
