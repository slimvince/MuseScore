"""cost_model.py - the time of one span's analysis by its number of events, from run 9's stored growth outputs (read only).
usage: cost_model.py <run 9 study/study dir> <out.json>
Prints, per population: load/slice/assembly ms, decode ms per event by size band, steps per run, references."""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
root, out = Path(sys.argv[1]), {}
for pop in ("i", "ii", "iii"):
    load, asm, slc, rows, refs, steps, ends = [], [], [], [], [], defaultdict(list), defaultdict(int)
    for f in sorted((root / pop).glob("*.jsonl")):
        nev = None
        for x in f.read_text(encoding="utf-8").splitlines():
            if not x.strip():
                continue
            d = json.loads(x)
            if d["type"] == "header":
                nev = d["nEvents"]
            elif d["type"] == "reference":
                refs.append((f.stem, nev, d["loadMs"], d["decodeMs"], d["assemblyMs"]))
            elif d["type"] == "selection" and "steps" in d:
                steps[d["step"]].append(len(d["steps"])); ends[d["end"]] += 1
                for s in d["steps"]:
                    if not s["reusedReference"]:
                        rows.append((s["nEvents"], s["decodeMs"])); load.append(s["loadMs"]); asm.append(s["assemblyMs"]); slc.append(s["sliceMs"])
    r = np.array(rows, float)
    print(pop, "steps", len(r), "load ms median/mean", np.median(load), np.mean(load), "assembly", np.mean(asm), "slice", np.mean(slc))
    bands = [0, 4, 8, 16, 32, 64, 128, 256, 512, 1 << 30]
    out[pop] = {"load": float(np.mean(load) + np.mean(asm) + np.mean(slc)), "bands": []}
    for a, b in zip(bands, bands[1:]):
        m = (r[:, 0] > a) & (r[:, 0] <= b)
        if m.sum():
            per = r[m, 1].sum() / r[m, 0].sum()
            out[pop]["bands"].append([b, float(per)])
            print(f"   events {a}-{b}: n {m.sum()}, decode ms/event {per:.1f}, mean decode ms {r[m,1].mean():.0f}")
    print("   steps per run", {k: (float(np.mean(v)), max(v)) for k, v in steps.items()}, dict(ends))
    t = np.array([x[3] for x in refs]) / 1000
    e = np.array([x[1] for x in refs])
    print(f"   references {len(refs)}: decode s sum {t.sum():.0f} median {np.median(t):.1f} max {t.max():.0f}; events sum {e.sum()} max {e.max()}")
    if pop == "iii":
        for x in refs:
            print("      ", x[0], x[1], "events", round(x[3] / 1000), "s")
    out[pop]["refs"] = refs
Path(sys.argv[2]).write_text(json.dumps(out), encoding="utf-8")
