#!/usr/bin/env python3
"""What one run folder of R_flag_dumps.py shows of the situations the changed code handles (a supplement to the
reading in R_commit_list.md: it says how much of a dump's range the 20 chorales exercise). No analysis is run.
Usage: python R_reached_in_outputs.py <run folder>"""
import json
import sys
from collections import Counter
from pathlib import Path

folder = Path(sys.argv[1])


def load(flag):
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((folder / flag).glob("*.json"))}


def with_any(d, f):
    return sum(1 for v in d.values() if f(v))


fs = load("dump-fullspine")
regs = [r for v in fs.values() for r in v["regions"]]
print(f"--dump-fullspine: {len(fs)} scores, {len(regs)} slices; decisions {dict(Counter(r['l4Decision'] for r in regs))}")
print(f"  fine-grain override fired: {sum(v['overrodeCommits'] for v in fs.values())} slices in "
      f"{with_any(fs, lambda v: v['overrodeCommits'])} scores; abstained slices the resolver resolved "
      f"{sum(r['l4Decision'] == 'Abstain' and r['l5Resolved'] for r in regs)}; open marks {sum(v['openMarkUnits'] for v in fs.values())}")
mods = [m for v in fs.values() for m in v["modulations"]]
print(f"  modulations listed {len(mods)}, isModulation {sum(m['isModulation'] for m in mods)}, recompute fired "
      f"{sum(v['modulationsConfirmed'] for v in fs.values())} in {with_any(fs, lambda v: v['modulationsConfirmed'])} scores")
print(f"  cadences {sum(len(v['cadences']) for v in fs.values())}; picked phrase ticks in "
      f"{with_any(fs, lambda v: v['phraseBoundaryTicks'])} scores; measure 0 {sum(r['measureNumber'] == 0 for r in regs)}")
for flag in ("decode-keymode", "decode-chords"):
    d = load(flag)
    rs = [r for v in d.values() for r in v["regions"]]
    print(f"--{flag}: {len(d)} scores, {len(rs)} slices, uncertain {sum(r['uncertain'] for r in rs)}, "
          f"measure 0 {sum(r['measureNumber'] == 0 for r in rs)}, beat not 1 {sum(r['beat'] != 1 for r in rs)}"
          + (f", chord symbols {len({r['chordSymbol'] for r in rs})} distinct, alternatives {sum(len(r['alternatives']) for r in rs)}"
             if flag == "decode-chords" else ""))
d = load("reachback-ab")
print(f"--reachback-ab: {sum(v['rangeCount'] for v in d.values())} ranges, changed by reach-back "
      f"{sum(v['changedCount'] for v in d.values())} in {with_any(d, lambda v: v['changedCount'])} scores")
d = load("diagnose-measures")
bl = [b for v in d.values() for b in v["diagnose_measures"]]
real = [b for b in bl if "error" not in b]
print(f"--diagnose-measures: {len(real)} blocks and {len(bl) - len(real)} not-found stubs; repeated-number files "
      f"{sorted(s for s, v in d.items() if any('occurrence' in b for b in v['diagnose_measures']))}, blocks with occurrence >= 2 "
      f"{sum(b.get('occurrence', 1) >= 2 for b in bl)}")
print(f"  template labels {dict(Counter(c['template_name'] for b in real for c in b['oracle_top']))}")
print(f"  qualities {sorted({c['quality'] for b in real for c in b['oracle_top'] + b['competition']})}")
d = load("dump-key-candidates")
en = [e for v in d.values() for e in v["key_candidate_dump"]]
print(f"--dump-key-candidates: {sum('error' not in e for e in en)} regions, {sum('error' in e for e in en)} stubs in "
      f"{sorted(s for s, v in d.items() if any('error' in e for e in v['key_candidate_dump']))}; tonic names "
      f"{sorted({c['tonicPc'] for e in en for c in e.get('candidates', [])})}")
d = load("dump-region-keymargin")
rs = [r for v in d.values() for r in v["regions"]]
print(f"--dump-region-keymargin: {len(rs)} regions, uncertain {sum(r['uncertain'] for r in rs)}, not {sum(not r['uncertain'] for r in rs)}")
d = load("dump-vl")
print(f"--dump-vl: {len(d)} scores, lines {dict(Counter(len(v['reducedLines']) for v in d.values()))}, motion events "
      f"{sum(len(v['motionEvents']) for v in d.values())}")
d = load("dump-fanout")
rs = [r for v in d.values() for r in v["regions"]]
print(f"--dump-fanout: {len(rs)} regions, with a fresh competition {sum(r['fanoutTotal'] > 0 for r in rs)}")
d = load("dump-joint-probe")
rs = [r for v in d.values() for r in v["regions"]]
print(f"--dump-joint-probe: {len(rs)} regions, carried alternative keys {sum(len(r['probe']['alternatives']) for r in rs)}")
