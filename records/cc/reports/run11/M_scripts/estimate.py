"""estimate.py - the queue's wall time (rule 16: 8 hours at up to 6 processes), before anything is measured.
usage: estimate.py <run 9 study/study> <out.txt>
Each click's spans are laid out on its piece's own events; a span costs run 9's time per event for its size band and population
(taken with 6 processes running); the number of steps before B ends a growth is drawn from run 9's growths of whole bars, and for
the sounding-set step, which nobody has measured, from three assumed means. The score's load time is the facts run's."""
import bisect, json, random, sys
from pathlib import Path
from common import CLICKS, M, ROUND, ROUNDS, SEED, STAGES, jl, load, write

RUN9 = Path(sys.argv[1])
model = json.loads((M / "est/cost_model.json").read_text(encoding="utf-8"))
C = json.loads((M / "M_clicks.json").read_text(encoding="utf-8"))["clicks"]


def ms(pop, n):
    b = model[pop]["bands"]
    return model[pop]["load"] + n * next((per for top, per in b if n <= top), b[-1][1])      # past run 9's largest span: its last band


last = {}                       # run 9: the last step of each growth, by population and step size
for pop in CLICKS:
    for f in (RUN9 / pop).glob("*.jsonl"):
        for x in jl(f):
            if x["type"] == "selection" and "steps" in x:
                last.setdefault((pop, x["step"]), []).append(x["steps"][-1]["k"])
last[("iii", 1)] = last[("iii", 2)]
out = []
for mean in (6, 12, 24):
    rng = random.Random(SEED)
    H, longest, stuck, deferred = {}, {}, {}, {}
    for pop in CLICKS:
        F = load(M / f"facts/{pop}.pkl")
        for pid, cs in C[pop].items():
            f = F[pid]
            starts, bars = [e[1] for e in f["events"]], [e[3] for e in f["events"]]
            lo, hi, n = bars[0], max(bars), len(starts)
            blo = {}
            for i, b in enumerate(bars):
                blo.setdefault(b, [i, i])[1] = i
            for r in range(0, len(cs), ROUND):
                t = f["wall"] * 1000
                for c in cs[r:r + ROUND]:
                    e0 = max(0, bisect.bisect_right(starts, c["start"]) - 1)
                    e1 = max(e0 + 1, bisect.bisect_left(starts, c["end"]))
                    b0, b1 = bars[e0], bars[min(e1, n) - 1]
                    done = set()
                    for unit, k9 in (("bar1", rng.choice(last[(pop, 1)])), ("bar2", rng.choice(last[(pop, 2)]))):
                        w = 1 if unit == "bar1" else 2
                        for k in range(0, min(k9, 32 // w) + 1):
                            a, b = (e0, e1) if k == 0 else (blo.get(max(lo, b0 - k * w), [0])[0], blo.get(min(hi, b1 + k * w), [0, n - 1])[1] + 1)
                            if (a, b) not in done:
                                done.add((a, b)); t += ms(pop, b - a)
                            if a == 0 and b == n:
                                break
                    never = k9 * 2 >= 16          # a growth that meets only empty steps does so in every unit
                    steps = 10 ** 6 if never else 2 + int(rng.expovariate(1 / (mean - 2)))
                    own = set()
                    for limit in (8, 16, 32):          # each side stops at the limit on its own; 16 and 32 share one run's analyses
                        a, b, held = e0, e1, False
                        for k in range(1, steps + 1):
                            a2 = a - 1 if a > 0 and b0 - bars[a - 1] <= limit else a
                            b2 = b + 1 if b < n and bars[b] - b1 <= limit else b
                            held |= (a2 == a and a > 0) or (b2 == b and b < n)
                            if (a2, b2) == (a, b):
                                break
                            a, b = a2, b2
                            if limit == 8:
                                t += ms(pop, b - a)
                            elif (a, b) not in own:
                                own.add((a, b))
                                deferred[(pop, r // ROUND)] = deferred.get((pop, r // ROUND), 0) + ms(pop, b - a)
                        if not held:
                            break
                        if limit == 8:
                            stuck[pop] = stuck.get(pop, 0) + 1
                H[(pop, r // ROUND)] = H.get((pop, r // ROUND), 0) + t
                longest[(pop, r // ROUND)] = max(longest.get((pop, r // ROUND), 0), t)
    h = lambda x: x / 3.6e6
    J = json.loads((M / "jobs/refs.json").read_text(encoding="utf-8"))[0]        # what is left to decode, by the job list
    left = {(j["pop"], j["id"]) for j in J}
    refs = {}          # run 9's own times; the pieces it did not run, by its time per event
    for pop in CLICKS:
        known = {x[0]: x[3] for x in model[pop]["refs"]}
        per = sum(known.values()) / sum(x[1] for x in model[pop]["refs"])
        F = load(M / f"facts/{pop}.pkl")
        refs[pop] = sum(known.get(i, per * len(F[i]["events"])) + F[i]["wall"] * 1000 for q, i in left if q == pop)
    cost = {"refs": h(sum(refs.values()))}
    for r in range(ROUNDS):
        cost[f"r{r + 1}"] = h(sum(v for (p, x), v in H.items() if x == r))
        cost[f"ext{r + 1}"] = h(sum(v for (p, x), v in deferred.items() if x == r))
    tot, row, last_stage = 0, [], None
    for s in STAGES:
        tot += cost[s]
        row.append(f"{s} {cost[s] / 6:.2f} ({tot / 6:.1f})")
        if tot / 6 > 8 and last_stage is None:
            last_stage = s
    out.append("  hours at 6 processes, stage (so far): " + ", ".join(row))
    out.append(f"  the 8 hours end in stage {last_stage}")
    out.append("  per population, process-hours: " + ", ".join(f"({p}) {h(sum(v for (q, _), v in H.items() if q == p)):.1f}" for p in CLICKS)
               + "; references " + ", ".join(f"({p}) {h(v):.1f}" for p, v in refs.items()) + f"; longest job {h(max(longest.values())):.2f} h")
write(sys.argv[2], "\n".join(out) + "\n")
print("\n".join(out))
