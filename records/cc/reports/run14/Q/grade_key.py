"""grade_key.py - piece Q, item 5: the clicks of run 13's answers whose local key turned from right to wrong or from wrong to right.
usage: grade_key.py <run 13's scratch folder S> <tools folder of the start commit> <out .json> [procs]
Run 13's own answers.py (records/cc/reports/run13/S_graders_answers.py) grades again: its function `one` for every piece; the two
conditions are its "local key, at the click's tick" line, word for word. Fails unless the counts are the ones in S_answers.json."""
import json, os, sys
from multiprocessing import Pool
S13, TOOLS, OUT = sys.argv[1:4] if len(sys.argv) > 3 else (os.environ["Q_S13"], os.environ["M_GRADER_TOOLS"], None)
os.environ["Q_S13"] = S13
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/graders")   # run 13's S_graders_*.py under their own names
import answers                                          # it names C:/w13/S/tools, which is gone; the three modules are unchanged
os.environ["M_GRADER_TOOLS"] = TOOLS
one = answers.one

if __name__ == "__main__":
    SP, D = answers.SP, answers.DATA
    before, after = SP + "/F/clicks_start", S13 + "/clicks_after"
    ids = json.load(open(SP + "/P/clicks/ids.json", encoding="utf-8"))
    C = json.load(open(os.path.dirname(D) + "/M_clicks.json", encoding="utf-8"))["clicks"]
    pops = {k: {p["id"]: p for p in v} for k, v in answers.populations().items()}
    jobs = []
    for i, (p, x) in ids.items():
        if p == "iii":
            continue
        want = [tuple(map(int, l.split())) for l in open(f"{SP}/P/clicks/{i}.txt") if l.strip()]
        cl = []
        for t, m in want:                               # as answers.py joins them
            c = next(c for c in C[p][x] if c["start"] == t and c["midi"] == m and c["index"] not in {q[0] for q in cl})
            cl.append((c["index"], c["end"], t, m))
        jobs.append((i, p, pops[p][x], before, after, cl, {}))
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as P:
        R = [(j[0], j[2], r) for j, rs in zip(jobs, P.imap(one, jobs, chunksize=4)) for r in rs]
    run13 = json.load(open(S13 + "/answers.json", encoding="utf-8"))
    out = []
    for p in ("i", "ii"):
        n = {"clicks": 0, "right_to_wrong": 0, "wrong_to_right": 0}
        for i, piece, r in R:
            if r["pop"] != p:
                continue
            b, a = r["side"]["before"], r["side"]["after"]
            if not (b["chord"] and a["chord"] and sum(b["at"][4:6]) and sum(a["at"][4:6])):
                continue
            n["clicks"] += 1
            way = "right_to_wrong" if b["at"][5] == 0 and a["at"][5] > 0 else "wrong_to_right" if b["at"][5] > 0 and a["at"][5] == 0 else None
            if way:
                n[way] += 1
                out.append(dict(pop=p, id=i, piece=piece["id"], score=piece["score"], click=r["click"], tick=r["tick"], midi=r["midi"], len=r["len"], way=way,
                                key_before=b["keytext"], key_after=a["keytext"], text_before=b["text"], text_after=a["text"], full_after=a["full"]))
        w = run13[p]["local key, at the click's tick"]
        print(p, n, "run 13:", {k: w[k] for k in n})
        assert all(w[k] == n[k] for k in n), "STOP: run 13's counts are not reproduced"
    json.dump(out, open(OUT, "w", encoding="utf-8", newline="\n"), indent=1)
    print(len(out), "clicks written")
