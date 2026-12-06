#!/usr/bin/env python3
"""Checks for one part of the research sorting -- run with python3 -I on staged copies, in the container only.

Written 2026-12-06 by the Cowork sitting booted on entry 1504, on the user's direction of 12:49 that day, from the
lessons recorded in entry 1505 section 2 item 8. It changes nothing in gen_research_ledger.py and decides nothing:
it runs that script, compares, searches and prints, and it STOPs (exit 1) on anything it cannot explain.

Five subcommands ("search" and "files" added 2026-12-06 by the Cowork sitting booted on entry 1512, on the user's
direction of 16:34 that day, entry 1512 section 3 item 1).

  stage-list <landed ledger> <sorting>
      Prints the Windows paths to stage once per session for the ledger, as JSON arrays of at most 50: the sources
      the landed ledger's header lists, the reconciliation file, the research repository's .git/index and .git/HEAD,
      and every research file a new-item row ("| N-") of the sorting cites at "`path:line`". A new owner-decision file
      in the research repository is not in an old header: the ledger script stops on a missing file, which shows it.

  run <research root> <ms root> <new sorting> <old sorting> <old ledger> --heading <text> --out <new ledger>
      [--src <file> ...]
      1. Builds a mirror of <ms root> holding <new sorting> and the seed file, runs gen_research_ledger.py (the copy
         beside this script) twice, STOPs unless the two outputs are byte-identical, writes --out, prints its SHA-256.
      2. Compares <old ledger> with the new one over the coverage rows ("| `path` | ext | status | pointer |"):
         STOPs if the set of paths or any extension differs, if a row changes status other than one of the part's
         own research files moving to "sorted", if one of the part's files does not move, or if the pointers of the
         other rows do not all move by one and the same amount. Prints how the shift is made up: the lines the new
         sorting adds or removes above the lowest old pointer among the moved rows, each changed line listed, and
         STOPs if their number differs from the shift or a change spans that line (added 2026-12-06 by the sitting
         booted on entry 1513, addition 3 of the user's direction of 16:34). Prints the lines outside the coverage
         rows that changed.
      3. The quotation check over the part: the section of <new sorting> from the "## " heading containing
         --heading to the next "## " heading. STOPs if <old sorting> already holds that heading (the check would then
         find the part's quotes in itself), if the count of quote marks is odd, or if any quoted string, with
         whitespace and typographic marks normalised, "**" removed and split at "…", is not found in the sources:
         every file the part names in backticks that exists under either root, the specifications and the seed file
         under <ms root>, every staged .md file under <ms root>/reading_pass/external_drafts (Codex's drafts and
         Astra's list), the component registry and internal atom index under <research root>, <old sorting>, and
         each --src.
      4. Line counts of the part's research files (its file table's rows).
      5. For every identifier the part names that has a row in <new sorting>, that row's batch heading.

  rows <sorting> <identifier> ...
      For each identifier, the batch heading its row sits under and the row's start.

  search <sorting> <term> ...
      For each term, a case-insensitive regular expression (a leading "=" makes it a whole word: "=Rowe" is \bRowe\b),
      prints the term and its hit count (the number of lines it matches), then for each hit the line number, the row
      identifier if the line is a table row (its first cell, whatever it holds), the whole batch heading the line sits under, and the start of the line. Never
      truncated: redirect it to a file and read the file whole.

  files <Codex's group summaries file> <Astra's distinct_new_items.md> --batch <text> --from <n> --to <m>
      For Codex's files n to m of the one "## Draft batch" heading containing <text> (STOP unless exactly one does), in
      the order of that batch's file table: the line of each file's table row with its "What it offers" and "Ledger
      identifiers" cells, the line of Codex's per-file section heading ("### `path`") if there is one in that batch,
      and every line of Astra's list naming the file in backticks (`path` or `path:line`), each with its line number
      and the "## " heading it sits under.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = "cowork_research_methods_comparison_l2_2026_12_02.md"
RECON = "PHASE6_CORPUS_DISCOVERY_RECONCILIATION_2026_11_20.md"
SPECS = ("FRAMEWORK.md", "cowork_derived_specification_l0_l1_2026_09_03.md",
         "cowork_derived_specification_l2_2026_10_10.md", "cowork_derived_specification_l3_2026_11_08.md",
         "cowork_derived_specification_voice_leading_axis_2026_12_02.md")
RESEARCH_INDEXES = ("PHASE6_ATOMIC_COMPONENT_REGISTRY.md", "PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md")
RESEARCH_WIN = "C:\\s\\ms-antigravity\\"
COV = re.compile(r"\| `([^`]+)` \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$")
ID = re.compile(r"(?<![-\w])(N-\d+|L\d-\d+[a-z]?|T\d+|C\d+|S\d+|MP-\d+|PM-\d+|OQ-L\d-\d+)\b")
stops = []


def stop(msg):
    stops.append(msg)
    print("STOP:", msg)


def read(p):
    return open(p, encoding="utf-8").read()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def section(text, heading):
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith("## ") and heading in l]
    if len(hits) != 1:
        return None, len(hits)
    i = hits[0]
    j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
    return "\n".join(lines[i:j]), 1


def heading_of(lines, n):
    h = [i for i in range(n + 1) if lines[i].startswith("## ")]
    return lines[h[-1]] if h else "(no heading)"


def row_index(lines):
    rows = {}
    for i, l in enumerate(lines):
        m = re.match(r"\| ([^|`]+?) \|", l)
        if m and ID.fullmatch(m.group(1).strip()) and m.group(1).strip() not in rows:
            rows[m.group(1).strip()] = i
    return rows


def norm(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2013", "-"),
                 ("\u2014", "-")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()


def coverage(p):
    cov, other = {}, []
    for l in read(p).split("\n"):
        m = COV.match(l)
        if m:
            cov[m.group(1)] = (m.group(2).strip(), m.group(3).strip(), m.group(4).strip())
        else:
            other.append(l)
    return cov, other


def cmd_stage_list(ledger, sorting):
    paths = []
    for l in read(ledger).split("\n"):
        if l.startswith("## ") and not l.startswith("## Sources read"):
            if paths:
                break
        m = re.match(r"- `(C:\\[^`]+)` `[0-9a-f]{64}`", l)
        if m:
            paths.append(m.group(1))
    for extra in (RECON, ".git\\index", ".git\\HEAD"):
        paths.append(RESEARCH_WIN + extra)
    cited = []
    for l in read(sorting).split("\n"):
        if l.startswith("| N-"):
            m = re.search(r"`([^`:]+):([0-9]+)`", l)
            if m and m.group(1) not in cited:
                cited.append(m.group(1))
    paths += [RESEARCH_WIN + c.replace("/", "\\") for c in cited]
    seen, out = set(), []
    for p in paths:
        if p not in seen:
            seen.add(p)
            out.append(p)
    print(f"{len(out)} paths ({len(cited)} cited by new-item rows); stage them in these calls:")
    for i in range(0, len(out), 50):
        print(json.dumps(out[i:i + 50]))


def run_ledger(rroot, mroot, sorting, out):
    tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(tmp, "reading_pass"))
    shutil.copy(sorting, os.path.join(tmp, "reading_pass", "research_sorting.md"))
    shutil.copy(os.path.join(mroot, SEED), os.path.join(tmp, SEED))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "gen_research_ledger.py"), rroot, tmp, out],
                       capture_output=True, text=True)
    if r.returncode:
        stop("gen_research_ledger.py failed: " + (r.stdout + r.stderr).strip()[-600:])
    return r.stdout.strip().split("\n")[-1] if r.stdout.strip() else ""


def cmd_run(a):
    rroot, mroot, newsort, oldsort, oldledger = a.pos
    # 1. the ledger, twice
    t1, t2 = a.out, a.out + ".second"
    summary = run_ledger(rroot, mroot, newsort, t1)
    run_ledger(rroot, mroot, newsort, t2)
    if stops:
        return
    if open(t1, "rb").read() != open(t2, "rb").read():
        stop("the two ledger runs differ")
    os.remove(t2)
    print("1. ledger:", summary)
    print("   identical on two runs; SHA-256", sha(t1))
    # the part
    part, n = section(read(newsort), a.heading)
    if part is None:
        stop(f"--heading matches {n} headings of the new sorting, not exactly one")
        return
    if section(read(oldsort), a.heading)[0] is not None:
        stop("the old sorting already holds the part's heading; pass the sorting as it was before the part")
    files = []
    for l in part.split("\n"):
        m = re.match(r"\| `([^`]+)` \|", l)
        if m and os.path.isfile(os.path.join(rroot, m.group(1))) and m.group(1) not in files:
            files.append(m.group(1))
    # 2. the comparison
    oc, oo = coverage(oldledger)
    nc, no = coverage(t1)
    print(f"2. coverage rows: old {len(oc)}, new {len(nc)}")
    if set(oc) != set(nc):
        stop(f"coverage paths differ: only old {sorted(set(oc) - set(nc))[:5]}, only new {sorted(set(nc) - set(oc))[:5]}")
    shifts = {}
    for k in oc:
        if k not in nc:
            continue
        if oc[k][0] != nc[k][0]:
            stop(f"extension changed for {k}")
        if oc[k][1] != nc[k][1]:
            ok = k in files and nc[k][1] == "sorted"
            print(f"   status: {k}: {oc[k][1]} -> {nc[k][1]}" + ("" if ok else "   <- not one of the part's files moving to sorted"))
            if not ok:
                stop(f"unexpected status change for {k}")
        elif oc[k][2] != nc[k][2]:
            pa, pb = re.search(r":(\d+)`?$", oc[k][2]), re.search(r":(\d+)`?$", nc[k][2])
            d = int(pb.group(1)) - int(pa.group(1)) if pa and pb else None
            shifts[d] = shifts.get(d, 0) + 1
    for f in files:
        if f in oc and not (oc[f][1] != "sorted" and nc[f][1] == "sorted"):
            stop(f"the part's file {f} did not move to sorted ({oc[f][1]} -> {nc[f][1]})")
        if f not in oc:
            print(f"   note: the part's file {f} has no coverage row")
    print("   pointer shifts of the other changed rows:", shifts)
    if len(shifts) > 1 or None in shifts:
        stop("pointer shifts are not one and the same amount")
    import difflib
    # how the shift is made up (addition 3 of the user's direction of 2026-12-06, 16:34)
    moved = [int(re.search(r":(\d+)`?$", oc[k][2]).group(1)) for k in oc if k in nc and oc[k][1] == nc[k][1]
             and oc[k][2] != nc[k][2] and re.search(r":(\d+)`?$", oc[k][2]) and re.search(r":(\d+)`?$", nc[k][2])]
    if moved and len(shifts) == 1 and None not in shifts:
        shift = next(iter(shifts))
        first = min(moved)
        ol, nl = read(oldsort).split("\n"), read(newsort).split("\n")
        total, listed = 0, []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ol, nl, autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            if i1 < first and i2 > first - 1 and not (i1 == i2 == first - 1):
                stop(f"a change in the sorting spans old line {first}, the first moved row's pointer")
                continue
            if i2 <= first - 1:
                total += (j2 - j1) - (i2 - i1)
                listed += [f"     - old {i + 1}: {ol[i][:150]}" for i in range(i1, i2)]
                listed += [f"     + new {j + 1}: {nl[j][:150]}" for j in range(j1, j2)]
        print(f"   the shift made up: lowest moved pointer is old line {first}; the new sorting adds {total:+d} "
              f"line(s) above it, in these changed lines:")
        for l in listed:
            print(l)
        if total != shift:
            stop(f"the lines added or removed above the first moved row ({total:+d}) differ from the shift ({shift:+d})")
    print("   lines outside the coverage rows that changed:")
    for l in difflib.unified_diff(oo, no, lineterm="", n=0):
        if not l.startswith(("---", "+++", "@@")):
            print("    ", l[:170])
    # 3. the quotation check
    srcs = []
    for p in re.findall(r"`([^`]+)`", part):
        p = re.sub(r":\d+$", "", p)
        for root in (rroot, mroot):
            q = os.path.join(root, p)
            if os.path.isfile(q) and q not in srcs:
                srcs.append(q)
    for p in SPECS + (SEED,):
        if os.path.isfile(os.path.join(mroot, p)):
            srcs.append(os.path.join(mroot, p))
        else:
            print(f"   note: {p} not staged; quotes from it will not be found")
    srcs += [os.path.join(rroot, p) for p in RESEARCH_INDEXES if os.path.isfile(os.path.join(rroot, p))]
    ext = os.path.join(mroot, "reading_pass", "external_drafts")
    for d, _, fs in os.walk(ext):
        srcs += [os.path.join(d, f) for f in sorted(fs) if f.endswith(".md")]
    srcs += [oldsort] + list(a.src)
    pool = " ".join(norm(read(s)) for s in dict.fromkeys(srcs))
    text = part.replace("\u201c", '"').replace("\u201d", '"')
    if text.count('"') % 2:
        stop("odd number of quote marks in the part; pairing would be wrong")
    quotes = re.findall(r'"([^"]*)"', text)
    missing = [q for q in quotes if not all(x.strip() in pool for x in norm(q).split("…") if x.strip())]
    print(f"3. quotation check: {len(quotes)} pairs, {len(missing)} not found, against {len(set(srcs))} sources")
    for q in missing:
        print("   not found:", norm(q)[:150])
    if missing:
        stop("quoted strings not found in the sources")
    # 4. line counts
    print("4. line counts of the part's research files:")
    for f in files:
        print(f"   {len(read(os.path.join(rroot, f)).splitlines())}  {f}")
    # 5. headings of the rows the part names
    lines = read(newsort).split("\n")
    rows = row_index(lines)
    named = [i for i in dict.fromkeys(ID.findall(part)) if i in rows]
    print("5. batch headings of the rows the part names:")
    for i in named:
        print(f"   {i}: {heading_of(lines, rows[i])[:130]}")


def cmd_rows(sorting, ids):
    lines = read(sorting).split("\n")
    rows = row_index(lines)
    for i in ids:
        if i not in rows:
            print(f"{i}: no row")
            continue
        print(f"{i}: {heading_of(lines, rows[i])[:130]}\n    {lines[rows[i]][:300]}")


def cmd_search(sorting, terms):
    lines = read(sorting).split("\n")
    for t in terms:
        pat = re.compile(r"\b(?:" + t[1:] + r")\b" if t.startswith("=") else t, re.I)
        hits = [i for i, l in enumerate(lines) if pat.search(l)]
        print(f"=== term {t!r}: {len(hits)} hit(s)")
        for i in hits:
            c = lines[i].split("|")
            rid = c[1].strip() if lines[i].startswith("|") and len(c) > 2 and not re.fullmatch(r"[-: ]*", c[1]) else "-"
            print(f"  line {i + 1} | row {rid} | under: {heading_of(lines, i)}")
            print(f"      {lines[i][:200]}")


def cmd_files(codex, astra, batch, lo, hi):
    cl = read(codex).split("\n")
    heads = [i for i, l in enumerate(cl) if l.startswith("## Draft batch") and batch in l]
    if len(heads) != 1:
        stop(f"--batch matches {len(heads)} '## Draft batch' headings of {codex}, not exactly one")
        return
    h = heads[0]
    end = next((k for k in range(h + 1, len(cl)) if cl[k].startswith("## ")), len(cl))
    print(f"draft batch heading at line {h + 1}; section to line {end}")
    hdr = next((k for k in range(h, end) if cl[k].startswith("| Research file |")), None)
    if hdr is None:
        stop("no file table ('| Research file |') in that draft batch")
        return
    cols = [c.strip() for c in cl[hdr].strip().strip("|").split("|")]
    if "What it offers" not in cols or "Ledger identifiers" not in cols:
        stop(f"the file table's header lacks a named column: {cols}")
        return
    rows = []
    for k in range(hdr + 2, end):
        if not cl[k].startswith("| `"):
            break
        rows.append(k)
    print(f"file table header at line {hdr + 1}; {len(rows)} file rows, lines {rows[0] + 1} to {rows[-1] + 1}")
    if not (1 <= lo <= hi <= len(rows)):
        stop(f"--from {lo} --to {hi} is outside the table's 1 to {len(rows)}")
        return
    al = read(astra).split("\n")
    for n in range(lo, hi + 1):
        k = rows[n - 1]
        cells = [c.strip() for c in cl[k].strip().strip("|").split("|")]
        if len(cells) != len(cols):
            stop(f"table row at line {k + 1} has {len(cells)} cells, the header {len(cols)}")
            continue
        path = cells[0].strip("`")
        print(f"\nfile {n}: {path}")
        print(f"  table row at line {k + 1}; What it offers: {cells[cols.index('What it offers')]!r}; "
              f"Ledger identifiers: {cells[cols.index('Ledger identifiers')]!r}")
        sec = [i for i in range(h, end) if cl[i].startswith("### ") and cl[i].strip() == f"### `{path}`"]
        print(f"  Codex's section heading: " + (", ".join(f"line {i + 1}" for i in sec) if sec else "none"))
        pat = re.compile(r"`" + re.escape(path) + r"(?::\d+)?`")
        hits = [i for i, l in enumerate(al) if pat.search(l)]
        print(f"  Astra's lines naming it: {len(hits)}")
        for i in hits:
            print(f"    line {i + 1} | under: {heading_of(al, i)}")
            print(f"        {al[i][:200]}")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    if args[0] == "stage-list" and len(args) == 3:
        cmd_stage_list(args[1], args[2])
    elif args[0] == "rows" and len(args) >= 3:
        cmd_rows(args[1], args[2:])
    elif args[0] == "search" and len(args) >= 3:
        cmd_search(args[1], args[2:])
    elif args[0] == "files":
        import argparse
        ap = argparse.ArgumentParser(prog="part_check.py files")
        ap.add_argument("pos", nargs=2)
        ap.add_argument("--batch", required=True)
        ap.add_argument("--from", dest="lo", type=int, required=True)
        ap.add_argument("--to", dest="hi", type=int, required=True)
        f = ap.parse_args(args[1:])
        cmd_files(f.pos[0], f.pos[1], f.batch, f.lo, f.hi)
    elif args[0] == "run":
        import argparse
        ap = argparse.ArgumentParser(prog="part_check.py run")
        ap.add_argument("pos", nargs=5)
        ap.add_argument("--heading", required=True)
        ap.add_argument("--out", required=True)
        ap.add_argument("--src", nargs="*", default=[])
        cmd_run(ap.parse_args(args[1:]))
    else:
        print(__doc__)
        return 2
    if stops:
        print(f"\n{len(stops)} STOP(s).")
        return 1
    print("\nNo STOP.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
