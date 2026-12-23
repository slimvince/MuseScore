#!/usr/bin/env python3
"""Checks of batch_analyze's dumps added by run 7's piece B5 (tools/batch_analyze.cpp).

Same arguments as test_batch_analyze_regressions.py (--batch-analyze, --repo-root). Every output is
written into a temporary folder; the repository is only read (a Bach chorale from tools/corpus/).

1. --dump-param-defaults (audit H-7.15-5): the dump lists every registered global and every
   ChordAnalyzerPreferences field the override grammar names, as delivered; writing each of them
   through --param-override and reading it back through the dump gives the written value (so the
   field writer, the field reader and the name list in paramoverride.cpp agree, name for name).
2. θ through --param-override (audit H-7.18-16): the four θ names are accepted; an impassable
   fine-grain base bar gives the --fullspine-no-override dump, and the four names set to the values
   the parameter dump reports give the dump of a run with no override file.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

PRESET = "Baroque"
# A chorale whose Baroque fullspine dump has fine-grain override fires (three at the start binary).
CHORALE = "bwv227.7"
THETA_NAMES = ("fineGrainOverrideBaseBar", "fineGrainOverrideConfidenceScale",
               "modulationOverrideBaseBar", "modulationOverrideConfidenceScale")
# The fullspine dump's two wall times differ from run to run; every comparison leaves them out.
WALL_TIME_KEYS = ("wallTimeLegacyMs", "wallTimeDecodeMs")


def run(batch_analyze: Path, args: list, ok_codes: tuple = (0,)) -> subprocess.CompletedProcess:
    completed = subprocess.run([str(batch_analyze), *[str(a) for a in args]],
                               check=False, capture_output=True, text=True)
    if completed.returncode not in ok_codes:
        raise AssertionError(
            f"batch_analyze {' '.join(str(a) for a in args)} exited {completed.returncode}\n"
            f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}")
    return completed


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def without(data: dict, keys) -> dict:
    return {k: v for k, v in data.items() if k not in keys}


def param_dump(batch_analyze: Path, out: Path, override: Path | None = None) -> dict:
    args = ["--dump-param-defaults", out, "--preset", PRESET]
    if override is not None:
        args += ["--param-override", override]
    run(batch_analyze, args)
    return load(out)


def fullspine(batch_analyze: Path, score: Path, out: Path, *flags) -> dict:
    run(batch_analyze, [score, out, "--preset", PRESET, "--dump-fullspine", *flags])
    return load(out)


def check_param_defaults(batch_analyze: Path, tmp: Path, score: Path) -> None:
    """H-7.15-5: every registered parameter is published and reads back what was written."""
    base = param_dump(batch_analyze, tmp / "params.json")
    globals_, fields = base.get("registeredGlobals"), base.get("prefsFields")
    if not isinstance(globals_, dict) or not isinstance(fields, dict) or not globals_ or not fields:
        raise AssertionError(f"--dump-param-defaults: no registeredGlobals/prefsFields: {base!r}")
    for name in ("kWStepIn", "kStepBudget", *THETA_NAMES):
        if name not in globals_:
            raise AssertionError(f"--dump-param-defaults: the registered global {name} is missing")
    if base.get("preset") != PRESET or base.get("paramOverride") is not None:
        raise AssertionError(f"--dump-param-defaults: preset/paramOverride {base.get('preset')!r}, "
                             f"{base.get('paramOverride')!r}")
    names = [("g", n) for n in sorted(globals_)] + [("f", n) for n in fields]
    # Two passes: value 1000 + k (an integer, exact in an int slot), then 0. A double or int slot
    # reads back 1000 + k and 0; a bool slot reads back 1 and 0.
    reads = []
    for label, values in (("sentinel", {n: 1000 + k for k, (_, n) in enumerate(names)}),
                          ("zero", {n: 0 for _, n in names})):
        override = tmp / f"params_{label}.txt"
        override.write_text("".join(f"{n} {v}\n" for n, v in values.items()), encoding="utf-8")
        reads.append((values, param_dump(batch_analyze, tmp / f"params_{label}.json", override)))
    (sentinel, d1), (_, d0) = reads
    for kind, name in names:
        section = "registeredGlobals" if kind == "g" else "prefsFields"
        v1, v0 = d1[section].get(name), d0[section].get(name)
        if v0 != 0 or v1 not in (sentinel[name], 1):
            raise AssertionError(
                f"--dump-param-defaults: {section}.{name} written {sentinel[name]} then 0 through "
                f"--param-override reads back {v1!r} then {v0!r}")
    if d1.get("paramOverride") != str(tmp / "params_sentinel.txt"):
        raise AssertionError(f"--dump-param-defaults: paramOverride {d1.get('paramOverride')!r}")


def check_theta_override(batch_analyze: Path, tmp: Path, score: Path) -> None:
    """H-7.18-16: θ reaches the fullspine dump through --param-override, and only by its values."""
    plain = fullspine(batch_analyze, score, tmp / "fs_plain.json")
    if not plain.get("overrodeCommits"):
        raise AssertionError(f"{CHORALE}: the plain fullspine dump has no override fire to remove")
    no_override = fullspine(batch_analyze, score, tmp / "fs_no_override.json", "--fullspine-no-override")

    impassable = tmp / "theta_impassable.txt"
    impassable.write_text("fineGrainOverrideBaseBar 1e9\n", encoding="utf-8")
    moved = fullspine(batch_analyze, score, tmp / "fs_theta_impassable.json",
                      "--param-override", impassable)
    if without(moved, WALL_TIME_KEYS) != without(no_override, WALL_TIME_KEYS):
        raise AssertionError("fineGrainOverrideBaseBar 1e9 must give the --fullspine-no-override dump")

    defaults = param_dump(batch_analyze, tmp / "theta_params.json")["registeredGlobals"]
    same = tmp / "theta_defaults.txt"
    same.write_text("".join(f"{n} {defaults[n]!r}\n" for n in THETA_NAMES), encoding="utf-8")
    unchanged = fullspine(batch_analyze, score, tmp / "fs_theta_defaults.json", "--param-override", same)
    if without(unchanged, WALL_TIME_KEYS) != without(plain, WALL_TIME_KEYS):
        raise AssertionError("θ set to its reported defaults must give the plain fullspine dump")


CHECKS = [
    check_param_defaults,
    check_theta_override,
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    batch_analyze = Path(args.batch_analyze)
    score = Path(args.repo_root) / "tools" / "corpus" / f"{CHORALE}.xml"

    failures = []
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        for check in CHECKS:
            try:
                check(batch_analyze, tmp, score)
                print(f"PASS {check.__name__}")
            except (AssertionError, KeyError, TypeError) as exc:
                failures.append(check.__name__)
                print(f"FAIL {check.__name__}: {exc}")
    if failures:
        print(f"batch_analyze B5 checks: {len(failures)} of {len(CHECKS)} failed")
        return 1
    print(f"batch_analyze B5 checks passed ({len(CHECKS)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
