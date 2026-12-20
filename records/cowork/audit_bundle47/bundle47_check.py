#!/usr/bin/env python3
"""The form check of one batch of the audit's blind pass over its portions 4 to 7, run together, by Opus.

Written 2026-12-20 from the third portion's form check (records/cowork/audit_portion3/p3_batch_check.py, which ran
seven times at once and was verified), changed for four portions in one bundle. A row batch `<portion>.<k>` writes a
verdict for every row of its batch (the row list's `batch` column) and its findings; the statement batches `4.S`
(the voice-leading axis's 27 statements, Shape 1 to 8, MP-1 to 6, SP-1 to 6, PW-1 to 4, VC-1 to 3) and `7.S` (the
measurement design's statements M-S1 to M-S74) locate every statement of their specification in the code, with their
searches and their remainder. It checks the FORM of a batch's tables against the row list and the specification,
never the judgment in them: every row of the batch has exactly one verdict line, every verdict is a word of its row's
family or UNCLEAR, never UNCLEAR for a constant (the ruling of 2026-12-16, 20:39), or `-` on a row whose code the pass
found to answer to a layer other than its portion's (voice-leading, write-back, outside, measurement for portions 4
to 7); every statement has exactly one outcome; every search's counts reconcile with its listed remainder; every
finding named is written and every finding written is named; every finding and search carries its batch.
It decides nothing.

Run, from anywhere:
    python3 -I bundle47_check.py --repo <repository folder> --commit <commit> --batch <4.1 ... 7.18, 4.S or 7.S> --out <output folder>

The row list `tools/audit/specaudit/bundle47_rows.csv` and the specification are read from the git objects of
<commit>; the output folder's files are read from disk (UTF-8, comma-separated, a header line each, as the dispatch
gives): for a row batch, verdicts.csv and findings.csv; for a statement batch, statements.csv, searches.csv,
remainder.csv and findings.csv. A finding is `F-<batch>-<number>` (F-4.1-3, F-7.S-12), a search `Q-<batch>-<number>`.
A place is `src/<file>:<line>` or `tools/<file>:<line>` of a file in the tree, never under tools/audit/.
A remainder line covers one file: its place is the file's first hit, its `hits` the file's hit count; a remainder
place is never in a file of its portion.
After the problems it prints the counts the report needs, each prefixed `COUNT`.

EXIT STATUS: 0 when no problem is printed; 1 when any is; 2 on a usage error, an unreadable input or a
failing git command. Each problem is printed on its own line as `PROBLEM <table>:<line> <what>`, then
one count line.
"""
import argparse
import csv
import io
import os
import re
import subprocess
import sys

ROWS = "tools/audit/specaudit/bundle47_rows.csv"
SPECS = {"4": "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
         "7": "cowork_derived_specification_measurement_design_2026_12_09.md"}
HOMES = {"4": "voice-leading", "5": "write-back", "6": "outside", "7": "measurement"}
BATCH = re.compile(r"^([4-7])\.([1-9]\d*|S)$")

FAMILY_OF_KIND = {
    "functions": "code", "decls": "code", "unit": "code", "io": "code", "file": "code",
    "literals": "constant",
    "fields": "derived", "crosslayer": "derived",
    "branches": "premise",
}
VERDICTS = {
    "code": {"SURVIVES"},
    "constant": {"ESTABLISHED", "UNFIT", "DEAD"},
    "derived": {"PUBLISHED", "SILOED", "TRAPPED", "DUPLICATED"},
    "premise": {"FACT", "THEORY", "RULED", "ASSUMPTION"},
}
RETIRES = re.compile(r"^RETIRES\(R([1-9]|10)\)$")
LAYERS = {"L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside", "test"}
DISAGREE = {"NONE", "CODE-WRONG", "SPEC-WRONG", "BOTH-WRONG", "BOTH-RIGHT-DIFFERENTLY", "MISSING"}
FIVE = DISAGREE - {"NONE"}
OUTCOMES = {"LOCATED", "PARTIAL", "ABSENT", "NOT-CODE", "UNCLEAR"}
FKINDS = {"DISAGREEMENT", "TAG", "OUTSIDE-UNIT", "ABSENT", "REMAINDER"}
PLACE = re.compile(r"^((?:src|tools)/[^:;\s]+):(\d+)$")

HEADERS = {
    "verdicts.csv": ["address", "unit", "kind", "family", "verdict", "tag_check", "compared", "assumes",
                     "publishes", "consumers", "edges", "reason", "disagreement", "finding"],
    "statements.csv": ["statement", "outcome", "located", "reason", "finding"],
    "searches.csv": ["search", "pattern", "purpose", "total", "in_portion", "outside"],
    "remainder.csv": ["search", "place", "hits", "disposition", "finding"],
    "findings.csv": ["finding", "kind", "five_way", "where", "text"],
}


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return r.stdout.decode("utf-8")


def read_table(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != HEADERS[name]:
        raise ValueError("%s: the header must be %s" % (name, ",".join(HEADERS[name])))
    out = []
    for n, r in enumerate(rows[1:], start=2):
        if not r or not "".join(r).strip():
            continue
        if len(r) != len(HEADERS[name]):
            raise ValueError("%s line %d: %d fields, expected %d" % (name, n, len(r), len(HEADERS[name])))
        out.append((n, dict(zip(HEADERS[name], [c.strip() for c in r]))))
    return out


def statement_ids(portion, spec):
    if portion == "4":
        ids = ["Shape-%s" % m for m in re.findall(r"^### Shape statement (\d+) ", spec, re.MULTILINE)]
        return ids + re.findall(r"^### [A-Za-z-]+ statement ((?:MP|SP|PW|VC)-\d+) ", spec, re.MULTILINE)
    return re.findall(r"^\*\*(M-S\d+)\.", spec, re.MULTILINE)


def place_ok(p, tree):
    m = PLACE.match(p)
    return bool(m) and m.group(1) in tree and not m.group(1).startswith("tools/audit/")


def finding_ids(cell):
    return [x.strip() for x in cell.split(";") if x.strip()] if cell and cell != "-" else []


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--batch", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    bm = BATCH.match(a.batch)
    if not bm or (bm.group(2) == "S" and bm.group(1) not in SPECS):
        print("bundle47_check: --batch must be <portion>.<k> for portions 4 to 7, or 4.S or 7.S", file=sys.stderr)
        return 2
    portion, stmt = bm.group(1), bm.group(2) == "S"
    HOME = HOMES[portion]
    names = ["statements.csv", "searches.csv", "remainder.csv", "findings.csv"] if stmt else ["verdicts.csv", "findings.csv"]
    try:
        allrows = list(csv.DictReader(io.StringIO(git(a.repo, "show", "%s:%s" % (a.commit, ROWS)))))
        spec = git(a.repo, "show", "%s:%s" % (a.commit, SPECS[portion])) if stmt else ""
        tree = set(git(a.repo, "ls-tree", "-r", "--name-only", a.commit).splitlines())
        t = {name: (read_table(a.out, name) if name in names else []) for name in HEADERS}
        for name in os.listdir(a.out):
            if name not in names:
                raise ValueError("%s: batch %s writes only %s" % (name, a.batch, ", ".join(names)))
        if not stmt and not any(r["batch"] == a.batch for r in allrows):
            raise ValueError("batch %s has no rows in the row list" % a.batch)
    except (OSError, ValueError, RuntimeError) as e:
        print("bundle47_check: %s" % e, file=sys.stderr)
        return 2
    rows = [r for r in allrows if not stmt and r["batch"] == a.batch]
    fid = re.compile(r"^F-%s-\d+$" % re.escape(a.batch))
    qid = re.compile(r"^Q-%s-\d+$" % re.escape(a.batch))
    kinds = FKINDS if stmt else FKINDS - {"REMAINDER"}

    problems = []

    def bad(where, what):
        problems.append("PROBLEM %s %s" % (where, what))

    portion_files = {r["file"] for r in allrows if r["portion"] == portion}
    expected = {}
    for r in rows:
        expected["%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"])] = r
    statements = statement_ids(portion, spec) if stmt else []

    findings = {}
    for n, f in t["findings.csv"]:
        w = "findings.csv:%d" % n
        if not fid.match(f["finding"]):
            bad(w, "finding id %r is not F-%s-<number>" % (f["finding"], a.batch))
        if f["finding"] in findings:
            bad(w, "finding %s written twice" % f["finding"])
        findings[f["finding"]] = f
        if f["kind"] not in kinds:
            bad(w, "kind %r not one of %s" % (f["kind"], sorted(kinds)))
        if f["kind"] in ("DISAGREEMENT", "ABSENT"):
            if f["five_way"] not in FIVE:
                bad(w, "five_way %r not one of %s" % (f["five_way"], sorted(FIVE)))
        elif f["five_way"] != "-":
            bad(w, "five_way must be - for kind %s" % f["kind"])
        if not f["where"] or not f["text"]:
            bad(w, "where and text must not be empty")
        elif f["kind"] != "OUTSIDE-UNIT" and not (stmt and f["kind"] == "ABSENT" and f["where"] == "-"):
            for p in [x.strip() for x in f["where"].split(";") if x.strip()]:
                if not place_ok(p, tree):
                    bad(w, "where %r is not src/ or tools/<file in the tree, not under tools/audit/>:<line>" % p)
    named = set()

    def use(where, cell, kinds):
        ids = finding_ids(cell)
        for i in ids:
            named.add(i)
            if i not in findings:
                bad(where, "finding %s is named but not written" % i)
            elif findings[i]["kind"] not in kinds:
                bad(where, "finding %s has kind %s, expected one of %s" % (i, findings[i]["kind"], sorted(kinds)))
        return ids

    seen = {}
    for n, v in t["verdicts.csv"]:
        w = "verdicts.csv:%d" % n
        addr = v["address"]
        if addr not in expected:
            bad(w, "address %s is not a row of the portion" % addr)
            continue
        if addr in seen:
            bad(w, "address %s has a verdict already at line %d" % (addr, seen[addr]))
            continue
        seen[addr] = n
        r = expected[addr]
        unit = r["unit"] or r["file"]
        if v["unit"] != unit:
            bad(w, "unit %r, the row list gives %r" % (v["unit"], unit))
        if v["kind"] != r["kind"]:
            bad(w, "kind %r, the row list gives %r" % (v["kind"], r["kind"]))
        fam = FAMILY_OF_KIND.get(r["kind"])
        if v["family"] != fam:
            bad(w, "family %r, the kind %s takes %r" % (v["family"], r["kind"], fam))
        tc = v["tag_check"]
        away = tc.startswith("WRONG:") and tc[6:] != HOME
        if away:
            ok = v["verdict"] == "-"
            if not ok:
                bad(w, "a row whose code answers to %s goes to that layer's portion: its verdict is -" % tc[6:])
        else:
            ok = v["verdict"] != "-" and ((v["verdict"] == "UNCLEAR" and fam != "constant") or v["verdict"] in VERDICTS.get(fam, set()) or (fam == "code" and RETIRES.match(v["verdict"])))
        if not ok and not away:
            bad(w, "verdict %r is not a word of the family %s" % (v["verdict"], fam))
        if tc != "CONFIRMED" and not (tc.startswith("WRONG:") and tc[6:] in LAYERS) \
                and not (tc.startswith("ADD:") and tc[4:] in LAYERS):
            bad(w, "tag_check %r is not CONFIRMED, WRONG:<layer> or ADD:<layer> (layers %s)" % (tc, sorted(LAYERS)))
        for col in ("compared", "assumes", "publishes", "consumers", "edges", "reason"):
            if not v[col]:
                bad(w, "%s is empty" % col)
        if v["disagreement"] not in DISAGREE:
            bad(w, "disagreement %r not one of %s" % (v["disagreement"], sorted(DISAGREE)))
        ids = use(w, v["finding"], FKINDS)
        if v["disagreement"] == "NONE" and any(findings.get(i, {}).get("kind") == "DISAGREEMENT" for i in ids):
            bad(w, "disagreement NONE names a finding of kind DISAGREEMENT")
        if v["disagreement"] in FIVE and not any(findings.get(i, {}).get("kind") == "DISAGREEMENT" for i in ids):
            bad(w, "a disagreement must name a finding of kind DISAGREEMENT")
        if away and v["disagreement"] != "NONE":
            bad(w, "a row that goes to another layer's portion takes disagreement NONE")
        if (tc.startswith("WRONG:") or tc.startswith("ADD:")) and not any(findings.get(i, {}).get("kind") == "TAG" for i in ids):
            bad(w, "a wrong or incomplete tag must name a finding of kind TAG")
        if v["verdict"] == "UNCLEAR" and not v["reason"]:
            bad(w, "UNCLEAR needs its reason")
    for addr in expected:
        if addr not in seen:
            bad("verdicts.csv", "row %s has no verdict" % addr)

    sseen = {}
    for n, s in t["statements.csv"]:
        w = "statements.csv:%d" % n
        if s["statement"] not in statements:
            bad(w, "statement %r is not a statement of the specification" % s["statement"])
            continue
        if s["statement"] in sseen:
            bad(w, "statement %s has an outcome already at line %d" % (s["statement"], sseen[s["statement"]]))
            continue
        sseen[s["statement"]] = n
        if s["outcome"] not in OUTCOMES:
            bad(w, "outcome %r not one of %s" % (s["outcome"], sorted(OUTCOMES)))
        places = [p.strip() for p in s["located"].split(";") if p.strip()] if s["located"] not in ("", "-") else []
        if s["outcome"] in ("LOCATED", "PARTIAL") and not places:
            bad(w, "%s needs at least one place" % s["outcome"])
        if s["outcome"] in ("ABSENT", "NOT-CODE") and places:
            bad(w, "%s takes no place (write -)" % s["outcome"])
        for p in places:
            if not place_ok(p, tree):
                bad(w, "place %r is not src/ or tools/<file in the tree, not under tools/audit/>:<line>" % p)
        if not s["reason"]:
            bad(w, "reason is empty")
        ids = use(w, s["finding"], FKINDS)
        if s["outcome"] in ("ABSENT", "PARTIAL") and not any(findings.get(i, {}).get("kind") == "ABSENT" for i in ids):
            bad(w, "%s must name a finding of kind ABSENT" % s["outcome"])
    for st in statements:
        if st not in sseen:
            bad("statements.csv", "statement %s has no outcome" % st)

    searches = {}
    for n, s in t["searches.csv"]:
        w = "searches.csv:%d" % n
        if not qid.match(s["search"]):
            bad(w, "search id %r is not Q-%s-<number>" % (s["search"], a.batch))
        if s["search"] in searches:
            bad(w, "search %s written twice" % s["search"])
        try:
            tot, inp, out = int(s["total"]), int(s["in_portion"]), int(s["outside"])
        except ValueError:
            bad(w, "total, in_portion and outside must be whole numbers")
            continue
        if tot != inp + out:
            bad(w, "total %d is not in_portion %d plus outside %d" % (tot, inp, out))
        if not s["pattern"] or not s["purpose"]:
            bad(w, "pattern and purpose must not be empty")
        searches[s["search"]] = (n, out)
    listed = {}
    files_seen = set()
    for n, r in t["remainder.csv"]:
        w = "remainder.csv:%d" % n
        if r["search"] not in searches:
            bad(w, "search %r is not in searches.csv" % r["search"])
            continue
        try:
            h = int(r["hits"])
        except ValueError:
            bad(w, "hits must be a whole number")
            continue
        if h < 1:
            bad(w, "hits must be at least 1")
        listed[r["search"]] = listed.get(r["search"], 0) + h
        fk = (r["search"], r["place"].split(":")[0])
        if fk in files_seen:
            bad(w, "file %s already has a remainder line for search %s" % fk[::-1])
        files_seen.add(fk)
        m = PLACE.match(r["place"])
        if not place_ok(r["place"], tree):
            bad(w, "place %r is not src/ or tools/<file in the tree, not under tools/audit/>:<line>" % r["place"])
        elif m.group(1) in portion_files:
            bad(w, "place %s is in a file of the portion; it is not remainder" % r["place"])
        if not r["disposition"]:
            bad(w, "disposition is empty")
        use(w, r["finding"], FKINDS)
    for sid, (n, out) in searches.items():
        if listed.get(sid, 0) != out:
            bad("searches.csv:%d" % n, "search %s: outside %d, remainder hits %d" % (sid, out, listed.get(sid, 0)))

    for k, f in findings.items():
        if k not in named and f["kind"] != "OUTSIDE-UNIT":
            bad("findings.csv", "finding %s is written but no row or statement names it" % k)

    for p in problems:
        print(p)
    from collections import Counter
    for (fam, word), c in sorted(Counter((v["family"], v["verdict"]) for _, v in t["verdicts.csv"]).items()):
        print("COUNT verdict %s %s %d" % (fam, word, c))
    for k, c in sorted(Counter(v["tag_check"] for _, v in t["verdicts.csv"]).items()):
        print("COUNT tag_check %s %d" % (k, c))
    for k, c in sorted(Counter(v["disagreement"] for _, v in t["verdicts.csv"]).items()):
        print("COUNT disagreement %s %d" % (k, c))
    for k, c in sorted(Counter(s["outcome"] for _, s in t["statements.csv"]).items()):
        print("COUNT outcome %s %d" % (k, c))
    for k, c in sorted(Counter(f["kind"] for f in findings.values()).items()):
        print("COUNT finding %s %d" % (k, c))
    print("bundle47 batch %s check: rows %d of %d, statements %d of %d, searches %d, remainder %d, findings %d, problems %d" % (
        a.batch, len(seen), len(expected), len(sseen), len(statements), len(searches), sum(listed.values()), len(findings),
        len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
