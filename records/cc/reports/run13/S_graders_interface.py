"""interface.py - THE ONE PLACE for the product mode's request and output field names (pieces P and Z name them).
Checked against the build by prove_build.py interface. Change only this file when P's or Z's names differ.

(L) at the landing; (P) read in P-1.patch, (Z) in Z-1.patch, 2026-12-24:
  selection by ticks   P  {"startTick": a, "endTick": b}
  step in bars         L  "stepBars": n
  sounding-set step    Z  "stepSoundingSetChanges": n in place of "stepBars"; output "step": n, "stepUnit": "soundingSetChanges",
                          and per step "fromTick", "toTick", the ticks reached (a step across a silence repeats its events)
  stopTest, emptyStep, limitBars, reuseAnalyses   L
  output, per step     L  k, measureLo, measureHi, reachesStart, reachesEnd, spanStartTick, spanEndTick, whole, stepMs, empty, reading
  output, per growth   L  selStartTick, selEndTick, steps, ending, cutOff, answered, answerStep, lastStep, growthMs"""

UNITS = ("bar1", "bar2", "snd1")
STEP_FIELDS = {"bar1": {"stepBars": 1}, "bar2": {"stepBars": 2}, "snd1": {"stepSoundingSetChanges": 1}}
ENDINGS = {"settled": "settled", "whole": "whole", "limit": "cut_limit", "emptyStep": "cut_E3", "noEvents": "no_events"}


def selection(a, b):
    return {"startTick": a, "endTick": b}


def setting(test, unit, rule="E1", limit=32):
    return {"stopTest": test, **STEP_FIELDS[unit], "emptyStep": rule, "limitBars": limit}


def request(ranges, settings, reuse, cap_score_s=3600):
    return {"mode": "product", "reuseAnalyses": reuse, "capScoreS": cap_score_s, "settings": [setting(*s) for s in settings],
            "selections": [selection(a, b) for a, b in ranges]}


def growths(lines, settings):
    """The growths of an output, each with the setting it ran under. The tool writes one line per selection and setting, the
    settings in the request's order inside each selection; a growth a score cap cut has "end": "capScore"."""
    out = []
    for x in lines:
        if x["type"] != "selection":
            continue
        n = sum(1 for o in out if o["index"] == x["index"]) if out and out[-1]["index"] == x["index"] else 0
        test, unit, rule, limit = settings[n]
        want = (int(unit[3:]), "soundingSetChanges" if unit.startswith("snd") else None)
        assert (x["step"], x.get("stepUnit")) == want and x["stopTest"] == test and x["emptyStep"] == rule and x["limitBars"] == limit, (x["index"], n)
        g = dict(index=x["index"], test=test, unit=unit, rule=rule, limit=limit, error=x.get("error"))
        if "error" not in x:
            end = x.get("ending")
            g.update(a=x["selStartTick"], b=x["selEndTick"], ending=ENDINGS[end] if end else "capped", answerStep=x.get("answerStep"),
                     lastStep=x.get("lastStep"), growthMs=x.get("growthMs"), answer=x.get("answer"),
                     steps=[dict(k=s["k"], lo=s["measureLo"], hi=s["measureHi"], s=s["spanStartTick"], e=s["spanEndTick"], whole=s["whole"], rs=s["reachesStart"], re=s["reachesEnd"],
                                 lt=s.get("fromTick"), rt=s.get("toTick"),
                                 empty=s["empty"], ms=s["stepMs"], reading=s["reading"]) for s in x["steps"]])
        out.append(g)
    return out
