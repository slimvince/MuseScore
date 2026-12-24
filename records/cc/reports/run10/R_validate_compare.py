#!/usr/bin/env python3
"""Establish R_compare_flags.py on known changes (#19): each case copies one run folder, changes the copy, and checks
the verdict and counts. Usage: python R_validate_compare.py <run folder> <work folder (new)>. No analysis is run."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from R_compare_flags import REMOVED  # noqa: E402
from R_flag_dumps import FLAGS  # noqa: E402

SRC, WORK = Path(sys.argv[1]), Path(sys.argv[2])


def case(name, change):
    folder = WORK / name
    shutil.copytree(SRC, folder)
    change(folder)
    r = subprocess.run([sys.executable, str(HERE / "R_compare_flags.py"), str(folder), str(SRC)],
                       capture_output=True, encoding="utf-8")
    rows = {m[1]: tuple(map(int, m.groups()[1:])) for m in
            re.finditer(r"^\| `--([\w-]+)` \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", r.stdout, re.M)}
    shutil.rmtree(folder)
    return r.returncode, rows, r.stdout


def edit(path, fn):
    path.write_bytes(fn(path.read_bytes().decode("utf-8")).encode("utf-8"))


def first(folder, flag):
    return sorted((folder / flag).glob("*.json"))[0]


def timings(folder):
    for flag, fields in REMOVED.items():
        for p in (folder / flag).glob("*.json"):
            for f in fields:
                edit(p, lambda t: re.sub(rf'("{f}": )[-\d.e+]+', r"\g<1>123.456", t))


def one_value(folder):
    """The last number in the first file of every flag that is not a timing value, plus 1."""
    for flag in FLAGS:
        p = first(folder, flag)
        t = p.read_bytes().decode("utf-8")
        spots = [m for m in re.finditer(r'"(\w+)": (\d+)(?=[,}\s])', t) if m[1] not in REMOVED.get(flag, {})]
        m = spots[-1]
        p.write_bytes((t[:m.start(2)] + str(int(m[2]) + 1) + t[m.end(2):]).encode("utf-8"))


def before_28b050e76d(folder):
    """What the start's two list outputs become without commit 28b050e76d's additions."""
    for p in (folder / "diagnose-measures").glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        kept = [e for e in d["diagnose_measures"] if e.get("occurrence", 1) == 1]
        for e in kept:
            e.pop("occurrence", None), e.pop("occurrences", None)
        if kept != d["diagnose_measures"] or len(kept) != len(json.loads(p.read_text(encoding="utf-8"))["diagnose_measures"]) \
                or '"occurrence"' in p.read_text(encoding="utf-8"):
            d["diagnose_measures"] = kept
            p.write_text(json.dumps(d), encoding="utf-8")
    for p in (folder / "dump-key-candidates").glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        kept = [e for e in d["key_candidate_dump"] if "error" not in e]
        if len(kept) != len(d["key_candidate_dump"]):
            d["key_candidate_dump"] = kept
            p.write_text(json.dumps(d), encoding="utf-8")


def pattern_plus_one(folder):
    before_28b050e76d(folder)
    for flag, key in (("diagnose-measures", '"score": '), ("dump-key-candidates", '"finalScore": ')):
        for p in (folder / flag).glob("*.json"):
            edit(p, lambda t: re.sub(re.escape(key) + r"[-\d.]+", key + "99.5", t, count=1))


def main():
    WORK.mkdir(parents=True)
    n = len(list((SRC / FLAGS[0]).glob("*.json")))
    checks = []

    def check(name, ok, got):
        checks.append(ok)
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {got}")

    code, rows, _ = case("unchanged", lambda f: None)
    check("an exact copy is identical", code == 0 and all(r == (n, n, 0, 0) for r in rows.values()) and len(rows) == 10, code)
    code, rows, _ = case("timings", timings)
    check("changed timing values are not a difference", code == 0, code)
    code, rows, _ = case("crlf", lambda f: [p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
                                            for g in FLAGS for p in (f / g).glob("*.json")])
    check("CRLF against LF is not a difference", code == 0, code)
    code, rows, _ = case("one", one_value)
    check("one changed number per flag is found, in one file each, with no pattern named",
          code == 1 and all(r == (n, n - 1, 1, 0) for r in rows.values()), rows)
    code, rows, out = case("space", lambda f: edit(first(f, "dump-vl"), lambda t: t.replace('"stem": ', '"stem":  ', 1)))
    check("a white-space change is found", code == 1 and rows["dump-vl"] == (n, n - 1, 1, 0) and "format or order" in out,
          rows["dump-vl"])
    code, rows, _ = case("missing", lambda f: first(f, "dump-fanout").unlink())
    check("a missing file is found", code == 1 and rows["dump-fanout"] == (n, n - 1, 1, 0), rows["dump-fanout"])
    code, rows, _ = case("pattern", before_28b050e76d)
    d, k = rows["diagnose-measures"], rows["dump-key-candidates"]
    check("without 28b050e76d's additions: every differing file is named as its pattern, no other flag differs",
          code == 1 and d[2] == d[3] > 0 and k[2] == k[3] > 0
          and all(r[2] == 0 for g, r in rows.items() if g not in ("diagnose-measures", "dump-key-candidates")),
          f"diagnose-measures {d}, dump-key-candidates {k} (files, identical, differing, patterned)")
    code, rows, _ = case("pattern_plus", pattern_plus_one)
    check("with one further change in every file, no file is named as a pattern",
          code == 1 and rows["diagnose-measures"] == (n, 0, n, 0) and rows["dump-key-candidates"] == (n, 0, n, 0),
          (rows["diagnose-measures"], rows["dump-key-candidates"]))
    WORK.rmdir()
    print("ALL PASS" if all(checks) else "FAILED")
    return 0 if all(checks) else 1


raise SystemExit(main())
