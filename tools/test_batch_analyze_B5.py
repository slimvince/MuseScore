#!/usr/bin/env python3
"""Checks of batch_analyze's dumps added by run 7's piece B5 (tools/batch_analyze.cpp).

Same arguments as test_batch_analyze_regressions.py (--batch-analyze, --repo-root). Every output is
written into a temporary folder; the repository is only read (a Bach chorale from tools/corpus/).
The dumps are the old analysis's, so every run but the --joint-inference one passes --legacy-analysis.

1. --dump-param-defaults (audit H-7.15-5): the dump lists every registered global and every
   ChordAnalyzerPreferences field the override grammar names, as delivered; writing each of them
   through --param-override and reading it back through the dump gives the written value (so the
   field writer, the field reader and the name list in paramoverride.cpp agree, name for name).
2. θ through --param-override (audit H-7.18-16): the four θ names are accepted; an impassable
   fine-grain base bar gives the --fullspine-no-override dump, and the four names set to the values
   the parameter dump reports give the dump of a run with no override file.
3. --fullspine-fire-trace (audits H-7.18-8, F-7.18-7): the trace only adds fields; each region's
   reading without any fire equals the --fullspine-no-override dump's reading; a slice is marked
   re-resolved exactly when it is abstained and after a fire, and changed exactly when re-resolved
   with a reading that differs; a fired slice's contradiction exceeds its published bar; per
   modulation, the published override decision is the bar test at the published bar, the fires
   counted match modulationsConfirmed, and moving the F-A θ moves the decision.
4. --dump-manifest (audits H-7.18-9, H-7.7-17): the dump opens with a manifest stamping the dump
   flag, preset, analysisPath, fine-grain override state, the override file's sha256 and the
   arguments; the rest of the dump is unchanged; the flag, and --fullspine-fire-trace, are refused
   where they would be dropped unseen.
5. --joint-probe-key-menu (audit H-7.8-20): the joint-probe dump gains only "jointKeyMenu", whose
   segments are the --joint-inference output's regions (ticks and key) and whose key axis holds the
   committed key at its committed index; the flag is refused without --dump-joint-probe.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

PRESET = "Baroque"
# A chorale whose Baroque fullspine dump has fine-grain override fires (three at the start binary).
CHORALE = "bwv227.7"
# A chorale whose Baroque fullspine dump has two modulations, cadential weights 6 and 6.85, home-key
# confidence about 0.867 (the start binary): both fire at the default bar (1 + c); at a base bar of
# 5.5 (bar about 6.37) one fires and one does not.
MODULATION_CHORALE = "bwv284"
TRACE_TOP_KEYS = ("reresolvedAfterFireUnits", "changedByFireUnits")
TRACE_REGION_KEYS = ("l5NoOverrideRootPitchClass", "l5NoOverrideQuality", "l5NoOverrideOpenMark",
                     "l5ReresolvedAfterFire", "l5ChangedByFire", "l5OverrideBar")
TRACE_MODULATION_KEYS = ("overrideTested", "overrideFired", "overrideContradiction",
                         "overrideIncumbentConfidence", "overrideBar", "overrideSlicesReread")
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
    args = ["--dump-param-defaults", out, "--preset", PRESET, "--legacy-analysis"]
    if override is not None:
        args += ["--param-override", override]
    run(batch_analyze, args)
    return load(out)


# The fullspine dumps already made in this process, by the batch_analyze path and the argument list
# without the output path: a check that needs the dump of an argument list another check has already
# run reads that dump (parsed as soon as its command wrote it) instead of running the command again
# (the checks of H-7.18-16 and H-7.18-8 both need the plain and the --fullspine-no-override dump of
# CHORALE, and the check of H-7.18-9 the latter). Only argument lists of plain strings are kept: a file argument (--param-override's)
# is never matched, since its content could differ between two calls with the same name.
_FULLSPINE_DUMPS: dict = {}


def fullspine(batch_analyze: Path, score: Path, out: Path, *flags) -> dict:
    args = [score, out, "--preset", PRESET, "--legacy-analysis", "--dump-fullspine", *flags]
    reusable = all(isinstance(f, str) for f in flags)
    key = (str(batch_analyze), *(str(a) for i, a in enumerate(args) if i != 1))
    if reusable and key in _FULLSPINE_DUMPS:
        return copy.deepcopy(_FULLSPINE_DUMPS[key])
    run(batch_analyze, args)
    dump = load(out)
    if reusable:
        _FULLSPINE_DUMPS[key] = copy.deepcopy(dump)
    return dump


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


def without_trace(data: dict) -> dict:
    out = without(data, TRACE_TOP_KEYS + WALL_TIME_KEYS)
    out["regions"] = [without(r, TRACE_REGION_KEYS) for r in data.get("regions", [])]
    out["modulations"] = [without(m, TRACE_MODULATION_KEYS) for m in data.get("modulations", [])]
    return out


def check_fire_trace(batch_analyze: Path, tmp: Path, score: Path) -> None:
    """H-7.18-8: the slices the fine-grain fires re-resolve, and the reading without any fire."""
    plain = fullspine(batch_analyze, score, tmp / "ft_plain.json")
    traced = fullspine(batch_analyze, score, tmp / "ft_traced.json", "--fullspine-fire-trace")
    no_override = fullspine(batch_analyze, score, tmp / "ft_no_override.json", "--fullspine-no-override")
    if without_trace(traced) != without(plain, WALL_TIME_KEYS):
        raise AssertionError("--fullspine-fire-trace must only add its fields to the fullspine dump")
    regions, no_regions = traced["regions"], no_override["regions"]
    if len(regions) != len(no_regions):
        raise AssertionError(f"region counts {len(regions)} != {len(no_regions)}")
    fired = [i for i, r in enumerate(regions) if r["l5OverrodeCommit"]]
    if not fired:
        raise AssertionError(f"{CHORALE}: no fine-grain fire to trace")
    reresolved = changed = 0
    for i, (r, n) in enumerate(zip(regions, no_regions)):
        mine = (r["l5NoOverrideRootPitchClass"], r["l5NoOverrideQuality"], r["l5NoOverrideOpenMark"])
        theirs = (n["rootPitchClass"], n["quality"], n["openMark"])
        if mine != theirs:
            raise AssertionError(f"region {i}: reading without a fire {mine} != the "
                                 f"--fullspine-no-override dump's {theirs}")
        want_reresolved = r["l4Decision"] == "Abstain" and i > fired[0]
        if r["l5ReresolvedAfterFire"] != want_reresolved:
            raise AssertionError(f"region {i}: l5ReresolvedAfterFire {r['l5ReresolvedAfterFire']} "
                                 f"!= {want_reresolved}")
        final = (r["rootPitchClass"], r["quality"], r["openMark"])
        want_changed = want_reresolved and final != mine
        if r["l5ChangedByFire"] != want_changed:
            raise AssertionError(f"region {i}: l5ChangedByFire {r['l5ChangedByFire']} != {want_changed} "
                                 f"(final {final}, without a fire {mine})")
        reresolved += want_reresolved
        changed += want_changed
        bar = r["l5OverrideBar"]
        if (bar is None) != (r["l4Decision"] != "Commit"):
            raise AssertionError(f"region {i}: l5OverrideBar {bar!r} on a {r['l4Decision']} slice")
        # The contradiction is published with 4 significant digits; the bar at full precision.
        if r["l5OverrodeCommit"] and not r["l5OverrideContradiction"] >= bar * (1 - 1e-3):
            raise AssertionError(f"region {i}: a fire whose contradiction {r['l5OverrideContradiction']} "
                                 f"does not exceed its bar {bar}")
    if reresolved == 0:
        raise AssertionError(f"{CHORALE}: no abstained slice after a fire")
    if (traced["reresolvedAfterFireUnits"], traced["changedByFireUnits"]) != (reresolved, changed):
        raise AssertionError(f"counts ({traced['reresolvedAfterFireUnits']}, {traced['changedByFireUnits']}) "
                             f"!= the regions' ({reresolved}, {changed})")


def modulation_decisions(dump: dict) -> list:
    """The modulations' published override decisions, each checked against the bar test."""
    conf = dump["keyConfidence"]
    out = []
    for k, m in enumerate(dump["modulations"]):
        if m["overrideTested"] != m["isModulation"]:
            raise AssertionError(f"modulation {k}: overrideTested {m['overrideTested']} but isModulation "
                                 f"{m['isModulation']}")
        if abs(m["overrideIncumbentConfidence"] - conf) > 1e-5 * max(1.0, abs(conf)):
            raise AssertionError(f"modulation {k}: incumbent confidence {m['overrideIncumbentConfidence']} "
                                 f"is not the home-key confidence {conf}")
        want = m["overrideTested"] and m["overrideContradiction"] > m["overrideBar"]
        if m["overrideFired"] != want:
            raise AssertionError(f"modulation {k}: overrideFired {m['overrideFired']} but the bar test "
                                 f"{m['overrideContradiction']} > {m['overrideBar']} gives {want}")
        out.append(m["overrideFired"])
    if sum(out) != dump["modulationsConfirmed"]:
        raise AssertionError(f"{sum(out)} fires published, modulationsConfirmed {dump['modulationsConfirmed']}")
    return out


def check_modulation_override_decision(batch_analyze: Path, tmp: Path, score: Path) -> None:
    """F-7.18-7: the §5.4 override decision per modulation, at the default and at a moved θ."""
    mscore = score.parent / f"{MODULATION_CHORALE}.xml"
    default = fullspine(batch_analyze, mscore, tmp / "fa_default.json", "--fullspine-fire-trace")
    if not any(m["isModulation"] for m in default["modulations"]):
        raise AssertionError(f"{MODULATION_CHORALE}: no modulation to test")
    fired_default = modulation_decisions(default)
    conf = min(1.0, max(0.0, default["modulations"][0]["overrideIncumbentConfidence"]))
    params = param_dump(batch_analyze, tmp / "fa_params.json")["registeredGlobals"]
    for m in default["modulations"]:
        want_bar = params["modulationOverrideBaseBar"] + params["modulationOverrideConfidenceScale"] * conf
        if abs(m["overrideBar"] - want_bar) > 1e-12:
            raise AssertionError(f"overrideBar {m['overrideBar']} != baseBar + confidenceScale * c = {want_bar}")
    moved_file = tmp / "fa_theta.txt"
    moved_file.write_text("modulationOverrideBaseBar 5.5\n", encoding="utf-8")
    moved = fullspine(batch_analyze, mscore, tmp / "fa_moved.json", "--fullspine-fire-trace",
                      "--param-override", moved_file)
    fired_moved = modulation_decisions(moved)
    if fired_moved == fired_default:
        raise AssertionError(f"modulationOverrideBaseBar 5.5 left the decisions {fired_default} unchanged")


def check_dump_manifest(batch_analyze: Path, tmp: Path, score: Path) -> None:
    """H-7.18-9, H-7.7-17: the manifest stamps how the dump was made, and adds nothing else."""
    out = tmp / "mf_fullspine.json"
    flags = ["--legacy-analysis", "--dump-fullspine", "--dump-manifest", "--fullspine-no-override"]
    run(batch_analyze, [score, out, "--preset", PRESET, *flags])
    stamped = load(out)
    if next(iter(stamped)) != "dumpManifest":
        raise AssertionError(f"the dump's first field is {next(iter(stamped))!r}, not dumpManifest")
    m = stamped["dumpManifest"]
    want = {"dumpFlag": "--dump-fullspine", "preset": PRESET, "analysisPath": "fullspine",
            "fineGrainOverride": "disabled", "jointInferenceRequested": False, "paramOverride": None,
            "paramOverrideSha256": None,
            "arguments": [str(score), str(out), "--preset", PRESET, *flags]}
    got = {k: m.get(k) for k in want}
    if got != want:
        raise AssertionError(f"dumpManifest {got!r} != {want!r}")
    if m.get("batchAnalyze", {}).get("size") != batch_analyze.stat().st_size:
        raise AssertionError(f"dumpManifest.batchAnalyze {m.get('batchAnalyze')!r}")
    no_override = fullspine(batch_analyze, score, tmp / "mf_no_override.json", "--fullspine-no-override")
    if without(stamped, ("dumpManifest",) + WALL_TIME_KEYS) != without(no_override, WALL_TIME_KEYS):
        raise AssertionError("--dump-manifest must add only the dumpManifest object")

    live = tmp / "mf_live.json"
    run(batch_analyze, [score, live, "--preset", PRESET, "--legacy-analysis", "--dump-fullspine",
                        "--dump-manifest"])
    if load(live)["dumpManifest"].get("fineGrainOverride") != "live":
        raise AssertionError("a fullspine dump without --fullspine-no-override must stamp 'live'")

    km_plain, km_stamped = tmp / "mf_km_plain.json", tmp / "mf_km_stamped.json"
    run(batch_analyze, [score, km_plain, "--preset", PRESET, "--legacy-analysis", "--dump-region-keymargin"])
    run(batch_analyze, [score, km_stamped, "--preset", PRESET, "--legacy-analysis", "--dump-region-keymargin",
                        "--dump-manifest"])
    km = load(km_stamped)
    if (km["dumpManifest"].get("analysisPath"), km["dumpManifest"].get("fineGrainOverride")) \
            != ("region-keymargin", None):
        raise AssertionError(f"keymargin dumpManifest {km['dumpManifest']!r}")
    if without(km, ("dumpManifest",)) != load(km_plain):
        raise AssertionError("--dump-manifest must add only the dumpManifest object to the keymargin dump")

    override = tmp / "mf_override.txt"
    override.write_text("fineGrainOverrideBaseBar 2.5\n", encoding="utf-8")
    params = tmp / "mf_params.json"
    run(batch_analyze, ["--dump-param-defaults", params, "--preset", PRESET, "--param-override", override,
                        "--dump-manifest", "--legacy-analysis"])
    pm = load(params)["dumpManifest"]
    if pm.get("paramOverrideSha256") != hashlib.sha256(override.read_bytes()).hexdigest() \
            or pm.get("paramOverride") != str(override):
        raise AssertionError(f"param dump manifest {pm!r}")

    # Refused where the flag would be dropped unseen.
    for label, args in (
            ("--dump-manifest on the standard output", [score, tmp / "x1.json", "--dump-manifest", "--legacy-analysis"]),
            ("--fullspine-fire-trace without --dump-fullspine",
             [score, tmp / "x2.json", "--fullspine-fire-trace", "--legacy-analysis"]),
            ("--dump-param-defaults with --dump-fullspine",
             ["--dump-param-defaults", "--dump-fullspine", "--legacy-analysis"])):
        completed = run(batch_analyze, args, ok_codes=(0, 1))
        if completed.returncode != 1:
            raise AssertionError(f"{label}: exit {completed.returncode}, expected 1")


def check_joint_key_menu(batch_analyze: Path, tmp: Path, score: Path) -> None:
    """H-7.8-20: the joint arm's key menu beside the legacy probe, from the joint arm's own decode."""
    plain, menu_out, joint_out = tmp / "jk_plain.json", tmp / "jk_menu.json", tmp / "jk_joint.json"
    run(batch_analyze, [score, plain, "--preset", PRESET, "--legacy-analysis", "--dump-joint-probe"])
    run(batch_analyze, [score, menu_out, "--preset", PRESET, "--legacy-analysis", "--dump-joint-probe",
                        "--joint-probe-key-menu"])
    # The <artifact-dir> argument triggers the joint arm; its fitted values are compiled in.
    run(batch_analyze, [score, joint_out, "--preset", PRESET, "--joint-inference",
                        score.parent.parent / "joint_estimator"])
    menu = load(menu_out)
    if without(menu, ("jointKeyMenu",)) != load(plain):
        raise AssertionError("--joint-probe-key-menu must add only the jointKeyMenu object")
    jk = menu["jointKeyMenu"]
    if jk.get("ok") is not True or not jk.get("segments"):
        raise AssertionError(f"jointKeyMenu not ok or empty: {jk.get('ok')!r}, {jk.get('error')!r}")
    segs = [(s["startTick"], s["endTick"], s["key"]) for s in jk["segments"]]
    joint_regions = [(r["startTick"], r["endTick"], r["key"]) for r in load(joint_out)["regions"]]
    if segs != joint_regions:
        raise AssertionError(f"the menu's segments are not the --joint-inference regions: "
                             f"{len(segs)} vs {len(joint_regions)}; first difference "
                             f"{next(((a, b) for a, b in zip(segs, joint_regions) if a != b), None)}")
    for k, s in enumerate(jk["segments"]):
        keys, scores, committed = s["keys"], s["scores"], s["committed"]
        if not keys or len(keys) != len(scores) or not 0 <= committed < len(keys) \
                or keys[committed] != s["key"]:
            raise AssertionError(f"segment {k}: key axis {keys!r} / {len(scores)} scores / committed "
                                 f"{committed} does not hold the committed key {s['key']!r}")
    completed = run(batch_analyze, [score, tmp / "x3.json", "--joint-probe-key-menu", "--legacy-analysis"],
                    ok_codes=(0, 1))
    if completed.returncode != 1:
        raise AssertionError(f"--joint-probe-key-menu without --dump-joint-probe: exit "
                             f"{completed.returncode}, expected 1")


CHECKS = [
    check_param_defaults,
    check_theta_override,
    check_fire_trace,
    check_modulation_override_decision,
    check_dump_manifest,
    check_joint_key_menu,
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
