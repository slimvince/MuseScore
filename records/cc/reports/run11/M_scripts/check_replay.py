"""check_replay.py - evaluate.py against the invented loop (rehearse/fake_tool.py, written from Z-1.patch apart from evaluate.py), with random
empty steps and readings so that many growths reach the limits. No analysis process. usage (rehearsal variables set): check_replay.py <out>"""
import os, random, sys, types
from collections import Counter
from itertools import product
from pathlib import Path
import interface as itf
from common import populations, write
from evaluate import evaluate, needs_own, pick
from grading import reading
from make_jobs import EXT, GROW, clicks

out = sys.argv[1]
src = Path(os.environ["M_ROOT"]).parent / "fake_tool.py"
text = src.read_text(encoding="utf-8")
C, n, bad, own, asked, ends = clicks(), 0, [], 0, 0, Counter()
for q in ("i", "ii"):
    for p in populations()[q]:
        sys.argv = ["fake", p["score"], "NUL", "--none"]
        mod = types.ModuleType("fk")
        mod.__file__ = str(src)
        exec(compile(text[:text.index('if args[0] == "--span-study":')], "fk", "exec"), mod.__dict__)
        for noise in (0.0, 0.6, 0.9, 0.985):
            def analysis(s, e, a, b):
                g = random.Random(f"{p['id']}{s}{e}{noise}")
                if g.random() < noise:
                    return None
                v = g.choice("ab" if noise < 0.9 else "a")
                return [dict(start=max(a, s), end=min(b, e), tonicPc=0, isMajor=True, key="Cmaj", classKey=v, rootPc=0, quality="Maj", chordSymbol="x",
                             romanNumeral=v)]
            mod.analysis = analysis
            for c in C[q][p["id"]][:3]:
                def run(s):
                    st = itf.setting(*s)
                    steps, end, ans = mod.grow(c["start"], c["end"], st)
                    x = {"type": "selection", "index": 0, "step": st.get("stepBars", st.get("stepSoundingSetChanges")), "stopTest": s[0], "emptyStep": s[2],
                         "limitBars": s[3], "selStartTick": 0, "selEndTick": 0, "steps": steps, "ending": end, "answerStep": ans, "lastStep": steps[-1]["k"]}
                    if "stepBars" not in st:
                        x["stepUnit"] = "soundingSetChanges"
                    g = itf.growths([x], [s])[0]
                    for y in g["steps"]:
                        y["reading"] = reading(y["reading"])
                    return g
                runs = {g["unit"]: g for g in map(run, GROW)}
                asked += 1
                if needs_own(runs["snd1"]):
                    own += 1
                    runs.update({f"{g['unit']}@{g['limit']}": g for g in map(run, EXT)})
                for s in product("AB", itf.UNITS, ("E1", "E2", "E3"), (8, 16, 32)):
                    g = run(s)
                    r = pick(runs, g["unit"], g["limit"])[1]
                    e = evaluate(r, g["test"], g["rule"], g["limit"])
                    n += 1
                    ends[f"{g['unit']} {g['ending']}"] += 1
                    k = e["k"]
                    if k is None or (e["outcome"], e["ans"], k) != (g["ending"], g["answerStep"], g["lastStep"]) or [
                            (x["s"], x["e"], x["reading"]) for x in r["steps"][:k + 1]] != [(x["s"], x["e"], x["reading"]) for x in g["steps"]]:
                        bad.append((p["id"], c["index"], noise, s, e, g["ending"], g["answerStep"], g["lastStep"]))
t = f"{n} growths replayed, {len(bad)} differ {bad[:3]}; {own} of {asked} clicks needed the limits 16 and 32 of their own; endings {dict(ends)}"
write(out, t + "\n")
print(t)
