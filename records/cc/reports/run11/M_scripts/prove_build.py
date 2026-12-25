"""prove_build.py - before the queue: the build's product mode against what M assumes of it, and M's establishment (brief M, item 7).
usage: prove_build.py interface|combos|limits|step0|refs <exe> [ref dir ...]        one analysis process at a time, under the quota
interface  one chorale click under the queue's settings: accepted, every field interface.py names is there, the range is echoed.
combos     12 clicks on 4 pieces under all 54 combinations, fresh and reused analyses: fresh = reused, and every combination's ending,
           answer and last step = the replay (evaluate.py) of the queue's own sequences (with the extension run where 8 bars cut one).
step0      20 clicks drawn with the seed: step 0's span and events are the clicked range's, cut at every written note's begin and end
           by the independent reader (read_score.py), and the notes handed to the analysis are the sounding ones. If the output names
           step 0's notes ("inputNotes"), they are compared one by one; else their number, from the "guard" record, over all steps.
refs       12 whole-score decodes with the build = the .ours.json files taken over from the ref dirs, byte for byte after CRLF."""
import json, random, subprocess, sys, time
from collections import Counter
from itertools import product
from pathlib import Path
from common import CLICKS, M, SEED, env, jl, load, populations, quota, write
from evaluate import evaluate, needs_own, pick
from grading import reading
import interface as itf
from make_jobs import EXT, GROW, clicks

what, exe = sys.argv[1], sys.argv[2]
D = M / "prove"
P = {(q, p["id"]): p for q in CLICKS for p in populations()[q]}
lines, ok = [], True


def say(good, text):
    global ok
    ok &= good
    lines.append(("ok   " if good else "FAIL ") + text)
    print(lines[-1][:400], flush=True)


def tool(score, out, *args):
    while quota() < 1:
        time.sleep(15)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.unlink(missing_ok=True)
    r = subprocess.run([exe, score, str(out), *args], env=env(), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return r.returncode, r.stderr.decode("utf-8", "replace")[-500:]


def grow(tag, pop, pid, cs, settings, reuse, **more):
    req, out = D / f"{tag}.request.json", D / f"{tag}.jsonl"
    write(req, json.dumps({**itf.request([(c["start"], c["end"]) for c in cs], settings, reuse), **more}))
    rc, err = tool(P[(pop, pid)]["score"], out, "--span-study", str(req))
    if rc != 0:
        say(False, f"{tag}: exit {rc}: {err}")
        return None, None
    L = jl(out)
    return itf.growths(L, settings), L


C = clicks()
if what == "interface":
    pid = sorted(C["i"])[0]
    g, L = grow("interface", "i", pid, C["i"][pid][:2], GROW, True)
    if g:
        say(len(g) == 6, f"{len(g)} growths of 6")
        for x in g:
            c = C["i"][pid][x["index"]]
            say((x["a"], x["b"]) == (c["start"], c["end"]), f"{x['unit']} click {x['index']}: range {x['a']}-{x['b']} of {c['start']}-{c['end']}; "
                f"{len(x['steps'])} steps, {x['ending']}; spans {[(s['s'], s['e'], s['lo'], s['hi']) for s in x['steps']][:5]}")
            if x["unit"] == "snd1":
                w = [(a["lt"] - b["lt"], b["rt"] - a["rt"]) for a, b in zip(x["steps"], x["steps"][1:])]
                say(all(p >= 0 and q >= 0 and p + q > 0 for p, q in w), f"each sounding-set step adds on a side: {w[:6]}")
        print(json.dumps(L[0])[:900])
elif what == "limits":
    # as combos, on clicks whose growth meets the limit: looked for among movements whose whole-score analysis is empty
    E = {k.split("/", 1)[1] for k in json.loads((M / "jobs/refs_empty.json").read_text(encoding="utf-8")) if k.startswith("ii/")}
    F = load(M / "facts/ii.pkl")
    combos = [(t, u, r, li) for t, u, r, li in product("AB", itf.UNITS, ("E1", "E2", "E3"), (8, 16, 32))]
    n, bad, ends, tested, seen = 0, 0, Counter(), 0, 0
    # short bar steps first: which clicks are still unsettled after 8 bars on each side
    for pid in sorted(E, key=lambda i: len(F[i]["events"])):
        if tested >= 6:
            break
        cs = C["ii"][pid]
        look, _ = grow(f"limits_{pid}_look", "ii", pid, cs, [("B", "bar2", "E1", 8)], True)
        seen += len(cs)
        hard = [cs[g["index"]] for g in look or [] if g["ending"] == "cut_limit"][:2]
        if not hard:
            continue
        fresh, _ = grow(f"limits_{pid}_all", "ii", pid, hard, combos, True)
        seq, _ = grow(f"limits_{pid}_queue", "ii", pid, hard, GROW, True)
        ext, _ = grow(f"limits_{pid}_ext", "ii", pid, hard, EXT, True)
        if None in (fresh, seq, ext):
            continue
        tested += len(hard)
        for g in fresh + seq + ext:
            for s in g["steps"]:
                s["reading"] = reading(s["reading"])
        runs = {}
        for g in seq:
            runs.setdefault(g["index"], {})[g["unit"]] = g
        short = [i for i, r in runs.items() if needs_own(r["snd1"])]
        for g in ext:
            if g["index"] in short:
                runs[g["index"]][f"{g['unit']}@{g['limit']}"] = g
        for g in fresh:
            r = pick(runs[g["index"]], g["unit"], g["limit"])[1]
            e = evaluate(r, g["test"], g["rule"], g["limit"])
            n += 1
            ends[f"{g['unit']} {g['limit']} {g['ending']}"] += 1
            if e["k"] is None or (e["outcome"], e["ans"], e["k"]) != (g["ending"], g["answerStep"], g["lastStep"]) or [
                    (s["s"], s["e"], s["reading"]) for s in r["steps"][:e["k"] + 1]] != [(s["s"], s["e"], s["reading"]) for s in g["steps"]]:
                bad += 1
                say(False, f"{pid} click {hard[g['index']]['index']} {g['test']} {g['unit']} {g['rule']} {g['limit']}: replay {e}, tool {g['ending']} {g['answerStep']} {g['lastStep']}")
        say(True, f"{pid}: {len(hard)} clicks, {len(short)} needed the limits' own runs")
    say(n > 0 and bad == 0 and any("cut_limit" in k for k in ends), f"{n} growths compared, {bad} differ; {tested} clicks tested of {seen} looked at; endings {dict(ends)}")
elif what == "combos":
    rng = random.Random(f"{SEED}:combos")
    F = {q: load(M / f"facts/{q}.pkl") for q in ("i", "ii")}
    chosen = [("i", x) for x in rng.sample(sorted(C["i"]), 2)] + [("ii", x) for x in rng.sample([z for z in sorted(C["ii"]) if len(F["ii"][z]["events"]) < 600], 2)]
    combos = [(t, u, r, li) for t, u, r, li in product("AB", itf.UNITS, ("E1", "E2", "E3"), (8, 16, 32))]
    n, own, ends = 0, 0, Counter()
    for q, pid in chosen:
        cs = C[q][pid][:3]
        fresh, _ = grow(f"combos_{pid}_fresh", q, pid, cs, combos, False)
        reused, _ = grow(f"combos_{pid}_reused", q, pid, cs, combos, True)
        seq, _ = grow(f"combos_{pid}_queue", q, pid, cs, GROW, True)
        ext, _ = grow(f"combos_{pid}_ext", q, pid, cs, EXT, True)
        if None in (fresh, reused, seq, ext):
            continue
        clean = lambda G: [{**{k: v for k, v in g.items() if k != "growthMs"}, "steps": [{k: v for k, v in s.items() if k != "ms"} for s in g["steps"]]} for g in G]
        say(clean(fresh) == clean(reused), f"{pid}: {len(fresh)} fresh growths = reused")
        runs = {}
        for g in seq:
            for s in g["steps"]:
                s["reading"] = reading(s["reading"])
            runs.setdefault(g["index"], {})[g["unit"]] = g
        short = [i for i, r in runs.items() if needs_own(r["snd1"])]           # as the queue does: only where 8 bars leave it open
        for g in ext:
            for s in g["steps"]:
                s["reading"] = reading(s["reading"])
            if g["index"] in short:
                runs[g["index"]][f"{g['unit']}@{g['limit']}"] = g
        own += len(short)
        ends.update((g["unit"], g["limit"], g["ending"]) for g in fresh)
        for g in fresh:
            run = pick(runs[g["index"]], g["unit"], g["limit"])[1]
            e = evaluate(run, g["test"], g["rule"], g["limit"])
            a = None if e["ans"] is None else run["steps"][e["ans"]]["reading"]
            n += 1
            if (e["outcome"], e["ans"], e["k"]) != (g["ending"], g["answerStep"], g["lastStep"]) or (a is not None and a != reading(g["answer"])):
                say(False, f"{pid} click {g['index']} {g['test']} {g['unit']} {g['rule']} {g['limit']}: replay {e}, tool {g['ending']} {g['answerStep']} {g['lastStep']}")
    lines.append(f"     sounding-set clicks that needed the limits' own runs: {own}; growths by ending: {dict(ends)}")
    print(lines[-1])
    say(n == 12 * 54, f"{n} growths compared with the replay")
elif what == "step0":
    from read_score import read
    rng = random.Random(f"{SEED}:step0")
    chk = json.loads((M / "est/reader_check.json").read_text(encoding="utf-8"))     # only pieces the reader reads as the tool does
    pool = {q: [(q, pid, c) for pid in sorted(C[q]) if chk[q][pid]["equal"] for c in C[q][pid]] for q in CLICKS}
    draw = rng.sample(pool["i"], 8) + rng.sample(pool["ii"], 8) + rng.sample(pool["iii"], 4)
    held = 0
    for n, (q, pid, c) in enumerate(draw):
        R = read(P[(q, pid)]["score"])
        a, b = c["start"], c["end"]
        g, L = grow(f"step0_{n:02d}", q, pid, [c], [("A", "bar1", "E1", 8)], False, guard=True)
        if not g:
            continue
        inside = lambda s, e: [x for x in R["notes"] if x[0] < e and x[0] + x[1] > s and x[1] > 0]
        lattice = lambda s, e: sorted({s, e} | {t for x in R["notes"] for t in (x[0], x[0] + x[1]) if s < t < e})
        s0, notes = g[0]["steps"][0], inside(a, b)
        h = sum(x[0] < a for x in notes)
        held += h > 0
        raw = next(x for x in L if x["type"] == "selection")["steps"]
        tag = f"{q} {pid} click {c['index']} [{a}, {b}): {len(notes)} notes sound there, {h} held into it"
        say((s0["s"], s0["e"]) == (a, b) and raw[0].get("nEvents", -1) == len(lattice(a, b)) - 1,
            f"{tag}; span {s0['s']}-{s0['e']}, {raw[0].get('nEvents')} events, {len(lattice(a, b)) - 1} expected")
        if "inputNotes" in raw[0]:
            say(sorted((x[0], x[1], x[2] % 12) for x in raw[0]["inputNotes"]) == sorted((x[0], x[1], x[2] % 12) for x in notes), "     step 0's notes, one by one")
        else:
            gd = next((x for x in L if x["type"] == "guard" and x["scope"] == "selection"), None)
            got = gd["places"].get("decoder input", {}).get("entries") if gd else None
            want = sum(s["nEvents"] + len(inside(s["spanStartTick"], s["spanEndTick"])) for s in raw)
            say(got == want, f"     events and notes handed to the decoder over the {len(raw)} steps: {got}, expected {want} (numbers only)")
    say(held > 0, f"{held} of {len(draw)} clicks have a note held into them")
elif what == "refs":
    have = json.loads((M / "jobs/refs_have.json").read_text(encoding="utf-8"))
    rng = random.Random(f"{SEED}:refs")
    big = {k for q in ("ii", "iii") for k in [f"{q}/{i}" for i, f in load(M / f"facts/{q}.pkl").items() if len(f.get("events", [])) > 1500]}
    P2 = sorted(x for x in have if x not in big and not x.startswith("i/"))     # 12 of (ii) and (iii), and 12 of (i), each if reused
    P1 = sorted(x for x in have if x.startswith("i/"))
    for k in rng.sample(P2, min(12, len(P2))) + rng.sample(P1, min(12, len(P1))):
        q, pid = k.split("/", 1)
        out = D / f"ref_{pid}.ours.json"
        rc, err = tool(P[(q, pid)]["score"], out, "--preset", "Baroque", "--joint-inference", "C:/s/MS/tools/joint_estimator")
        same = out.exists() and out.read_bytes().replace(b"\r\n", b"\n") == Path(have[k]).read_bytes().replace(b"\r\n", b"\n")
        say(rc in (0, 3) and same, f"{k}: exit {rc}, equal to {have[k]}")
lines.append(f"OVERALL: {'PASS' if ok and lines else 'FAIL'}")
write(M / f"est/prove_{what}.txt", "\n".join(lines) + "\n")
print(lines[-1])
