"""Census of When in Rome folders holding two or more analysis files, classed by source.

Read-only. Usage: python3 census_dual_annotations.py <when_in_rome root> <out.tsv>
Writes one row per folder holding two or more analysis*.txt files, then prints a summary.
Source family is read from each file's 'Analyst:' header line only (rules in family()).
Written 2026-12-11 by the Cowork session (chapter 4 of the measurement design, desk simulation finding 6).
"""
import os, sys, subprocess, collections

def family(analyst):
    a = analyst.strip()
    if not a:
        return "not stated"
    if a.startswith("DCML members"):
        return "DCML (converted)"
    if "Bach Chorales Melody-Harmony" in a:
        return "BCMH (translated)"
    if "BPS dataset" in a:
        return "BPS (converted or edited from it)"
    if "TAVERN" in a and '"Encoder a"' in a:
        return "TAVERN encoder a"
    if "TAVERN" in a and '"Encoder b"' in a:
        return "TAVERN encoder b"
    if "and his computer" in a:
        return "Tymoczko and his computer"
    return "named analyst(s), When in Rome"

def header(path, key):
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.lower().startswith(key.lower() + ":"):
                return line.split(":", 1)[1].strip()
    return ""

root, out = sys.argv[1], sys.argv[2]
head = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
corpus = os.path.join(root, "Corpus")
rows = []
for d, _, files in os.walk(corpus):
    an = sorted(f for f in files if f.startswith("analysis") and f.endswith(".txt"))
    if len(an) < 2:
        continue
    fams = [(f, family(header(os.path.join(d, f), "Analyst"))) for f in an]
    rows.append((os.path.relpath(d, corpus).replace(os.sep, "/"), fams))
rows.sort()
with open(out, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("# when_in_rome HEAD %s\n" % head)
    fh.write("folder\tfiles and source families\tdistinct families\n")
    for d, fams in rows:
        fh.write("%s\t%s\t%d\n" % (d, "; ".join("%s=%s" % x for x in fams), len(set(f for _, f in fams))))
print("when_in_rome HEAD", head)
print("folders with two or more analysis files:", len(rows))
combo = collections.Counter()
for d, fams in rows:
    coll = "/".join(d.split("/")[:2])
    combo[(coll, " + ".join(sorted(set(f for _, f in fams))))] += 1
for (coll, c), n in sorted(combo.items()):
    print("%4d  %s  |  %s" % (n, coll, c))
