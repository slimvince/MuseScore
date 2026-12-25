"""evaluate.py - one stored step sequence under one combination: the product loop (jointboundedspan.cpp, growBoundedSpan) replayed.
A run: dict(unit, limit = the limit it ran under, ending, steps=[dict(k, lo, hi, s, e, whole, empty, ms, reading, ...)]), run with B, E1.

The limit. Bars: one run with the limit 32 holds the smaller limits. The sounding-set step (jointboundedspan.cpp, BoundarySide): each side
stops at its last boundary inside the limit while the other goes on, so once a side is held the spans are the limit's own. A run then
stands for another limit only up to the first step at which a side was held (free()); past it the other limit needs its own run."""
NEED = {"A": 2, "B": 3}
BARS = {"bar1": 1, "bar2": 2}


def ident(rd):
    return tuple(s[:5] for s in rd)           # start, end, tonicPc, isMajor, classKey: joint::sameReading


def free(run):
    """How many of a sounding-set run's steps no limit has touched: up to the first at which a side stood still short of the score's end."""
    S = run["steps"]
    for i, (a, b) in enumerate(zip(S, S[1:]), 1):
        if (b["lt"] == a["lt"] and not a["rs"]) or (b["rt"] == a["rt"] and not a["re"]):
            return i
    return len(S)


def pick(runs, unit, limit):
    """The run to read a combination from, and its key: the limit's own where there is one, else the one with 8 bars."""
    k = f"{unit}@{limit}"
    k = k if k in runs else unit
    return k, runs.get(k)


def needs_own(run):
    """Whether a sounding-set run (B, E1, 8 bars) leaves the larger limits open. B with E1 ends last, so what settles it settles all."""
    return bool(run["steps"]) and run["ending"] != "capped" and evaluate(run, "B", "E1", 32)["outcome"] == "undeterminable"


def evaluate(run, test, rule, limit):
    """-> dict(outcome, k = the last step analyzed, ans = the answering step or None, held)."""
    equal, last = 0, None
    bars = BARS.get(run["unit"])
    own = run["limit"] == limit
    for s in run["steps"] if bars or own else run["steps"][:free(run)]:
        k = s["k"]
        if bars and k * bars > limit:
            return dict(outcome="cut_limit", k=k - 1, ans=last, held=False)
        if s["empty"]:
            if rule == "E3" and last is not None:
                return dict(outcome="cut_E3", k=k, ans=last, held=False)
            if rule != "E2":
                equal = 0
            held = False
        else:
            same = equal > 0 and ident(s["reading"]) == ident(run["steps"][last]["reading"])
            equal = equal + 1 if same else 1
            last = k
            held = equal >= NEED[test]
        if s["whole"]:
            return dict(outcome="whole", k=k, ans=last, held=held)
        if held:
            return dict(outcome="settled", k=k, ans=last, held=True)
    if run["ending"] == "cut_limit" and (own or (bars and limit < run["limit"])):
        return dict(outcome="cut_limit", k=run["steps"][-1]["k"], ans=last, held=False)
    return dict(outcome="undeterminable", k=None, ans=None, held=False)
