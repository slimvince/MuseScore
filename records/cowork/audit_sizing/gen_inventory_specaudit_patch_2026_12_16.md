# The generator's new mode for the audit's sizing run: five replacements in `tools/audit/gen_inventory.py`, 2026-12-16

> Written 2026-12-16 by the Cowork session started 01:50 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, for act 2 of `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md`, which says
> how they are applied and checked. **Algorithm: none.** A new mode of a measurement tool of the audit; no analysis code,
> specification or measured value of the analysis changes.
>
> **What the mode does.** `--layer specaudit` enumerates three populations and extracts the generator's kinds of row,
> its stand-ins for the five kinds protocol P1 of `cowork_audit_protocol.md` names (function definitions, numeric
> literals, header fields and declarations, branches, includes that leave a file's folder; and, for Python, file
> reads and writes), from every code file in them, with the extraction the
> other modes use, unchanged: **A**, every tracked file under `src/composing/`; **B**, the `tools/` domain that
> `list_instrument_scope()` enumerates; **C**, every tracked C++ file under `src/` outside `src/composing/` with an
> `#include` line naming a path that contains `composing/`. It reads and writes no tag of the July layers. With
> `--tags`, it validates a tag table written by judgment, counts files and rows per tag and status, and reconciles every
> sum against population A's totals (DT-26's arithmetic, which the ruling of 2026-12-16, 01:39 makes a rule of how the
> audit is run); with
> `--second`, it compares a second tag table over a sample and prints each agreement with its 95% Wilson interval
> (#24).
>
> **Checked by the writer on a clone of the central repository at `ba72321172…`** (Python 3.13, with the same files
> also run on 3.10, 3.11 and 3.12) [checked]: applying the five replacements below to the file at blob `953f83be1a…`
> gives blob `2bbbf6af4fdf552ac21a7435b672f952299cad39`; each *Current text* occurs once; the five July modes give
> byte-equal folders and equal standard output before and after the patch (the manifests compared without their
> `script_blob_sha`); the new mode's results are those the dispatch's act 2 gives; the four Python versions gave the
> same row lists.
>
> Each replacement is given as *Current text* and *New text*, each between two lines `~~~`; the text is what lies
> between those lines, without them.

### Replacement 1 — The module docstring's known limits of the extraction (one sentence on constructors, one on lambdas)

*Current text:*

~~~
  deeply-nested lambdas may be mis-attributed. --self-check prints per-file counts for
  the establish-the-instrument cross-check (#19).
~~~

*New text:*

~~~
  deeply-nested lambdas may be mis-attributed. A constructor whose member-initializer
  list stands between its parameter list and its body is counted once, but named by its
  last initializer and dated from the line its body opens (found 2026-12-16 at
  src/composing/analysis/decode/chordpathdecoder.h, where ChordPathDecoder at line 89 is
  the row m_level at line 91). In the three files of the 2026-12-16 hand check no lambda
  was counted as a function. --self-check prints per-file counts for the
  establish-the-instrument cross-check (#19).
~~~

### Replacement 2 — The module docstring's RUN list (two commands added)

*Current text:*

~~~
  python tools/audit/gen_inventory.py --self-check       # + per-file extraction counts
~~~

*New text:*

~~~
  python tools/audit/gen_inventory.py --self-check       # + per-file extraction counts
  python tools/audit/gen_inventory.py --layer specaudit  # the audit against the derived specifications:
                                                         # every file, no July tag → tools/audit/specaudit/
  python tools/audit/gen_inventory.py --layer specaudit --tags <table> [--second <table>]
                                                         # + counts per tag and status (see main_specaudit)
~~~

### Replacement 3 — The accepted values of --layer

*Current text:*

~~~
if AUDIT_LAYER not in ("l1l2", "l3", "l4", "l5", "oi199"):
    sys.stderr.write("unknown --layer %r (expected l1l2 | l3 | l4 | l5 | oi199)\n" % AUDIT_LAYER)
~~~

*New text:*

~~~
if AUDIT_LAYER not in ("l1l2", "l3", "l4", "l5", "oi199", "specaudit"):
    sys.stderr.write("unknown --layer %r (expected l1l2 | l3 | l4 | l5 | oi199 | specaudit)\n" % AUDIT_LAYER)
~~~

### Replacement 4 — DEEP_TAGS for the new mode

*Current text:*

~~~
    DEEP_TAGS = ("L5-DORMANT", "INSTRUMENT", "INSTRUMENT-HARNESS")
else:  # oi199
~~~

*New text:*

~~~
    DEEP_TAGS = ("L5-DORMANT", "INSTRUMENT", "INSTRUMENT-HARNESS")
elif AUDIT_LAYER == "specaudit":
    DEEP_TAGS = ()   # no tag selects a file: main_specaudit extracts from every code file
else:  # oi199
~~~

### Replacement 5 — The new mode's functions, inserted before main(), and main()'s first branch to them

*Current text:*

~~~
def main():
    self_check = "--self-check" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
~~~

*New text:*

~~~
# ── --layer specaudit: the inventory of the audit against the derived specifications ──
# Written 2026-12-16 for the sizing run of the code audit (the sixth phase). It reuses the
# extraction above unchanged and the tools/ enumeration of list_instrument_scope(), and it
# reads NO tag table of this file: TAG_RULES, the *_REFINE lists and INSTRUMENT_RULES are the
# July layers' authored tags, and a later audit must not inherit them (a tag is decided at the
# code). What it does, in two steps:
#   (1) `--layer specaudit`: enumerates three populations and extracts rows from EVERY code
#       file in them (no file is selected by a tag):
#         A  every tracked file under src/composing/;
#         B  the tools/ domain list_instrument_scope() enumerates (top-level tools/*.py, *.cpp,
#            *.json and tools/tests/*.py), counted apart;
#         C  every tracked C++ file under src/ outside src/composing/ with an #include line
#            naming a path that contains "composing/", counted apart (the scope check: code
#            outside the module that reaches into it).
#       It writes file_list.csv (per file: its population, kind, whether it lies under
#       src/composing/tests/, and its row counts), the row lists specaudit_*.csv, and
#       manifest.json. Nothing in them is a layer tag.
#   (2) `--layer specaudit --tags <tag table> [--second <second tag table>]`: runs (1), then
#       reads a tag table written by judgment for population A's files outside
#       src/composing/tests/ (header: file, tag, charters, status, reason; tab-separated),
#       validates it, tags the files under src/composing/tests/ `test` mechanically, and
#       writes tag_table.csv and counts.csv (files and rows per tag, per status class, per
#       tag and status class), with an arithmetic reconciliation of every sum against the
#       population's totals: exit 3 on any mismatch, exit 2 on an invalid table. With
#       --second, it compares a second tag table over a sample of the same files and writes
#       second_tagger_agreement.csv, printing each agreement with its 95% Wilson interval.
SPEC_TAGS = ("L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside", "mixed")
SPEC_CHARTERS = ("L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside")
SPEC_STATUS = re.compile(r"^(survives|unclear|(partly )?retires R(10|[1-9])(,R(10|[1-9]))*)$")
SPEC_CODE_EXTS = (".cpp", ".h", ".py")
SPEC_SEAM_EXTS = (".cpp", ".h", ".hpp", ".cc", ".cxx", ".mm")
SPEC_SEAM_INCLUDE = re.compile(r'^\s*#\s*include\s*[<"][^>"]*composing/')
SPEC_TESTS_DIR = "src/composing/tests/"
SPEC_ROW_KINDS = ("functions", "literals", "branches", "fields", "decls", "crosslayer", "io")


def spec_list_seam_scope():
    out = sh(["git", "ls-files", "src/"])
    found = []
    for l in out.splitlines():
        p = l.replace("\\", "/").strip()
        if not p or p.startswith(SCOPE_DIR + "/") or os.path.splitext(p)[1] not in SPEC_SEAM_EXTS:
            continue
        with open(os.path.join(REPO_ROOT, p), encoding="utf-8", errors="replace") as f:
            if any(SPEC_SEAM_INCLUDE.match(ln) for ln in f):
                found.append(p)
    return sorted(found)


def spec_extract(p):
    ext = os.path.splitext(p)[1]
    if ext not in SPEC_CODE_EXTS:
        return None
    with open(os.path.join(REPO_ROOT, p), encoding="utf-8") as f:
        orig = f.read()
    if ext == ".py":
        funcs, lits, branches, fields, cross, io = extract_python(orig, p)
        decls = []
    else:
        blanked = blank_code(orig)
        orig_lines = orig.split("\n")
        funcs = extract_functions(blanked)
        lits = extract_literals(blanked, orig_lines, funcs)
        branches = extract_branches(blanked, orig_lines, funcs)
        fields, decls = extract_fields_and_decls(blanked, orig_lines, p)
        cross = extract_crosslayer(orig, p)
        io = []
    return {"functions": funcs, "literals": lits, "branches": branches, "fields": fields,
            "decls": decls, "crosslayer": cross, "io": io}


def spec_wilson(k, n):
    if n == 0:
        return (0.0, 0.0)
    z = 1.959963984540054
    ph = k / n
    d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * ((ph * (1 - ph) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))


def spec_read_tags(path):
    rows, bad = {}, []
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    if not lines or lines[0].split("\t") != ["file", "tag", "charters", "status", "reason"]:
        return rows, ["header is not: file, tag, charters, status, reason (tab-separated)"]
    for n, l in enumerate(lines[1:], 2):
        c = l.split("\t")
        if len(c) != 5:
            bad.append("line %d: %d columns, not 5" % (n, len(c)))
            continue
        fp, tag, charters, status, reason = [x.strip() for x in c]
        ch = [x.strip() for x in charters.split(",") if x.strip()]
        if tag not in SPEC_TAGS:
            bad.append("line %d: tag %r not in %s" % (n, tag, ", ".join(SPEC_TAGS)))
        if tag == "mixed" and (len(ch) < 2 or len(set(ch)) != len(ch) or any(x not in SPEC_CHARTERS for x in ch)):
            bad.append("line %d: a mixed file names two or more distinct charters from %s" % (n, ", ".join(SPEC_CHARTERS)))
        if tag != "mixed" and ch:
            bad.append("line %d: charters given for a file that is not mixed" % n)
        if not SPEC_STATUS.match(status):
            bad.append("line %d: status %r is not survives, unclear, retires R<n>[,R<n>] or partly retires R<n>[,R<n>]" % (n, status))
        if not reason:
            bad.append("line %d: empty reason" % n)
        if fp in rows:
            bad.append("line %d: %s tagged twice" % (n, fp))
        rows[fp] = {"tag": tag, "charters": ",".join(ch), "status": status, "reason": reason}
    return rows, bad


def spec_status_class(status):
    if status.startswith("partly retires"):
        return "partly retires"
    if status.startswith("retires"):
        return "retires"
    return status


def main_specaudit(self_check):
    pops = [("A", p) for p in list_tracked()]
    pops += [("B", p) for p in list_instrument_scope()]
    pops += [("C", p) for p in spec_list_seam_scope()]
    file_rows, all_rows, per_pop = [], {k: [] for k in SPEC_ROW_KINDS}, {}
    for pop, p in pops:
        ext = os.path.splitext(p)[1]
        rec = spec_extract(p)
        counts = {k: (len(rec[k]) if rec else 0) for k in SPEC_ROW_KINDS}
        if rec:
            for k in SPEC_ROW_KINDS:
                for r in rec[k]:
                    all_rows[k].append({"file": p, **r})
        file_rows.append({"file": p, "population": pop, "kind": ext.lstrip(".") or "none",
                          "under_tests": "yes" if p.startswith(SPEC_TESTS_DIR) else "no", **counts})
        t = per_pop.setdefault(pop, {"files": 0, "code_files": 0, **{k: 0 for k in SPEC_ROW_KINDS}})
        t["files"] += 1
        t["code_files"] += 1 if rec else 0
        for k in SPEC_ROW_KINDS:
            t[k] += counts[k]
    write_csv(os.path.join(OUT_DIR, "file_list.csv"), file_rows,
              ["file", "population", "kind", "under_tests"] + list(SPEC_ROW_KINDS))
    cols = {"functions": ["file", "name", "start_line", "end_line"],
            "literals": ["file", "line", "value", "func", "context"],
            "branches": ["file", "line", "kind", "func", "context"],
            "fields": ["file", "line", "type_owner", "field_type", "name", "context"],
            "decls": ["file", "line", "type_owner", "name", "context"],
            "crosslayer": ["file", "line", "include", "resolved", "target_area"],
            "io": ["file", "line", "call", "func", "context"]}
    for k in SPEC_ROW_KINDS:
        write_csv(os.path.join(OUT_DIR, "specaudit_" + k + ".csv"), all_rows[k], cols[k])
    a_tests = [r for r in file_rows if r["population"] == "A" and r["under_tests"] == "yes"]
    a_rest = [r for r in file_rows if r["population"] == "A" and r["under_tests"] == "no"]
    manifest = {
        "instrument": "tools/audit/gen_inventory.py",
        "audit": "the code audit against the derived specifications: the inventory that sizes it (no tag of the July layers is read or written)",
        "audit_layer": AUDIT_LAYER,
        "head_commit": sh(["git", "rev-parse", "HEAD"]),
        "script_blob_sha": sh(["git", "hash-object", "tools/audit/gen_inventory.py"]),
        "corpus_hash": None,
        "corpus_note": "no corpus is read: the fire rates of P4 are not part of this inventory",
        "populations": {
            "A": "every tracked file under src/composing/",
            "B": "list_instrument_scope(): top-level tracked tools/*.py, *.cpp, *.json and tools/tests/*.py",
            "C": "every tracked file under src/ outside src/composing/ with an extension in %s and an #include line matching %s"
                 % (", ".join(SPEC_SEAM_EXTS), SPEC_SEAM_INCLUDE.pattern),
        },
        "extraction_method": "C++ (.cpp/.h, and in population C also .hpp/.cc/.cxx/.mm): regex/brace-depth scan over comment/string/preproc-blanked source (heuristic, over-capture-biased). Python (.py): exact `ast` scan. Other files: no rows. The same extraction as every other --layer; see the module docstring.",
        "totals": per_pop,
        "population_A_split": {
            "under_tests": {"files": len(a_tests), **{k: sum(r[k] for r in a_tests) for k in SPEC_ROW_KINDS}},
            "outside_tests": {"files": len(a_rest), **{k: sum(r[k] for r in a_rest) for k in SPEC_ROW_KINDS}},
        },
    }
    status = 0
    if "--tags" in sys.argv:
        status = spec_tags(file_rows, manifest)
    with open(os.path.join(OUT_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print("gen_inventory specaudit: populations (files / code files / functions literals branches fields decls crosslayer io):")
    for pop in ("A", "B", "C"):
        t = per_pop.get(pop, {"files": 0, "code_files": 0, **{k: 0 for k in SPEC_ROW_KINDS}})
        print("  %s %d / %d / %s" % (pop, t["files"], t["code_files"], " ".join(str(t[k]) for k in SPEC_ROW_KINDS)))
    for part in ("outside_tests", "under_tests"):
        t = manifest["population_A_split"][part]
        print("  A %s %d / %s" % (part, t["files"], " ".join(str(t[k]) for k in SPEC_ROW_KINDS)))
    if self_check:
        print("\n-- per-file extraction counts (establish-the-instrument cross-check) --")
        for r in file_rows:
            if r["kind"] in ("cpp", "h", "py", "hpp", "cc", "cxx", "mm"):
                print("  %s %-70s f=%3d lit=%4d br=%4d fld=%3d dcl=%3d x=%3d io=%3d" %
                      (r["population"], r["file"], r["functions"], r["literals"], r["branches"],
                       r["fields"], r["decls"], r["crosslayer"], r["io"]))
    sys.exit(status)


def spec_tags(file_rows, manifest):
    tags, bad = spec_read_tags(sys.argv[sys.argv.index("--tags") + 1])
    a = {r["file"]: r for r in file_rows if r["population"] == "A"}
    to_tag = sorted(p for p, r in a.items() if r["under_tests"] == "no")
    bad += ["untagged: %s" % p for p in to_tag if p not in tags]
    bad += ["tagged but not a file of population A outside src/composing/tests/: %s" % p
            for p in sorted(tags) if p not in to_tag]
    if bad:
        for b in bad:
            sys.stderr.write("TAG TABLE INVALID: " + b + "\n")
        return 2
    table = []
    for p in sorted(a):
        r = a[p]
        t = tags.get(p, {"tag": "test", "charters": "", "status": "n/a", "reason": "under src/composing/tests/ (tagged by the tool)"})
        table.append({"file": p, "tag": t["tag"], "charters": t["charters"], "status": t["status"],
                      "reason": t["reason"], **{k: r[k] for k in SPEC_ROW_KINDS}})
    write_csv(os.path.join(OUT_DIR, "tag_table.csv"), table,
              ["file", "tag", "charters", "status", "reason"] + list(SPEC_ROW_KINDS))
    groups = {}
    for r in table:
        sc = spec_status_class(r["status"])
        for gk, g in (("tag", r["tag"]), ("status", sc), ("tag+status", r["tag"] + " / " + sc)):
            t = groups.setdefault((gk, g), {"files": 0, **{k: 0 for k in SPEC_ROW_KINDS}})
            t["files"] += 1
            for k in SPEC_ROW_KINDS:
                t[k] += r[k]
    count_rows = [{"group_kind": gk, "group": g, **v} for (gk, g), v in sorted(groups.items())]
    write_csv(os.path.join(OUT_DIR, "counts.csv"), count_rows,
              ["group_kind", "group", "files"] + list(SPEC_ROW_KINDS))
    total = manifest["totals"]["A"]
    mism = []
    for gk in ("tag", "status", "tag+status"):
        for k in ("files",) + SPEC_ROW_KINDS:
            s = sum(v[k] for (g0, _), v in groups.items() if g0 == gk)
            if s != total[k]:
                mism.append("%s sum of %s is %d, population A has %d" % (gk, k, s, total[k]))
    manifest["tag_counts"] = {gk + ": " + g: v for (gk, g), v in sorted(groups.items())}
    manifest["reconciliation"] = "every sum equals population A's total" if not mism else mism
    print("tag table: %d files tagged by judgment, %d tagged test by the tool" %
          (len(to_tag), len(a) - len(to_tag)))
    for (gk, g), v in sorted(groups.items()):
        if gk != "tag+status":
            print("  %s %s: files %d functions %d branches %d" % (gk, g, v["files"], v["functions"], v["branches"]))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    if "--second" in sys.argv:
        second, bad2 = spec_read_tags(sys.argv[sys.argv.index("--second") + 1])
        bad2 += ["not tagged in the first table: %s" % p for p in sorted(second) if p not in tags]
        if bad2:
            for b in bad2:
                sys.stderr.write("SECOND TABLE INVALID: " + b + "\n")
            return 2
        out, kt, ks = [], 0, 0
        for p in sorted(second):
            f, s = tags[p], second[p]
            same_tag = f["tag"] == s["tag"] and set(f["charters"].split(",")) == set(s["charters"].split(","))
            same_status = f["status"] == s["status"]
            kt += same_tag
            ks += same_status
            out.append({"file": p, "first_tag": f["tag"], "first_charters": f["charters"],
                        "second_tag": s["tag"], "second_charters": s["charters"],
                        "tag_agrees": "yes" if same_tag else "no",
                        "first_status": f["status"], "second_status": s["status"],
                        "status_agrees": "yes" if same_status else "no"})
        write_csv(os.path.join(OUT_DIR, "second_tagger_agreement.csv"), out, list(out[0].keys()) if out else ["file"])
        n = len(second)
        lt, ht = spec_wilson(kt, n)
        ls, hs = spec_wilson(ks, n)
        manifest["second_tagger"] = {"files": n, "tag_agreements": kt, "status_agreements": ks,
                                     "tag_wilson95": [round(lt, 3), round(ht, 3)],
                                     "status_wilson95": [round(ls, 3), round(hs, 3)]}
        print("second tagger: files %d tag agreements %d (95%% Wilson %.3f to %.3f) status agreements %d (95%% Wilson %.3f to %.3f)"
              % (n, kt, lt, ht, ks, ls, hs))
    return 3 if mism else 0


def main():
    self_check = "--self-check" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    if AUDIT_LAYER == "specaudit":
        return main_specaudit(self_check)
~~~
