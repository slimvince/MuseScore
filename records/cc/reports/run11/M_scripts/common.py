"""common.py - paths, populations and small helpers shared by M's scripts (run 11)."""
import json, os, pickle, sys, time
from pathlib import Path

SP = Path("C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad")
M = Path(os.environ.get("M_ROOT", SP / "M"))          # M_ROOT and M_POPS: the rehearsal only
POPS = Path(os.environ.get("M_POPS", "C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/setup/populations.json"))
QUOTA = Path(os.environ["M_QUOTA"]) if "M_ROOT" in os.environ and "M_QUOTA" in os.environ else SP / "load/quota.json"    # M_QUOTA: the rehearsal only
SEED = 20261224
CLICKS = {"i": 10, "ii": 20, "iii": 10}
HELD = "measured on held code: U-1"      # binM = HEAD (P, O, Z) plus U-1, which is held; every figure carries this
ROUND = 2                       # clicks per piece in one round of the queue
ROUNDS = max(CLICKS.values()) // ROUND
# rounds 1 to 5: all populations; 6 to 10: (ii) only. extN: that round's sounding-set growths cut at 8 bars, run on to 32
STAGES = ["r1", "refs", "ext1"] + [f"{x}{r}" for r in range(2, ROUNDS + 1) for x in ("r", "ext")]


def populations():
    return json.loads(POPS.read_text(encoding="utf-8"))


def jl(path):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]


def quota(piece="M"):
    for _ in range(5):
        try:
            return int(json.loads(QUOTA.read_text(encoding="utf-8")).get(piece, 0))
        except Exception:
            time.sleep(1)
    return 0


def env():
    return dict(os.environ, QT_QPA_PLATFORM="offscreen")


def load(p):
    with open(p, "rb") as fh:
        return pickle.load(fh)


def save(x, p):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    with open(p, "wb") as fh:
        pickle.dump(x, fh)


def write(p, text):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(text, encoding="utf-8", newline="\n")
