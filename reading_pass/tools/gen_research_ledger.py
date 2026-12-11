"""Build the ledger of everything the external research proposes (step 2 of
`cowork_research_placement_procedure_2026_12_02.md`).

Usage: python3 -I gen_research_ledger.py <research_root> <ms_root> <out_md>

Reads only the research's own indexes, the files that define the identifiers those indexes
name, the corpus candidate register, the research inventory and the seed file; writes one
Markdown file. Run on staged copies; every source named below must be staged, with the research
repository's .git/index and .git/HEAD, reading_pass/research_sorting.md, and every file of ours a batch
heading there names.
Each entry: identifier, kind, title, the file and line where the index states it,
class (every entry starts "Not yet sorted") and destinations (empty until sorted).

Sources, in the order read:
  1. Method map            PHASE6_LEGAL_ASSEMBLY_GRAPH.md, §4 table rows "| P-... |", and
                           combinations its "Composite rule" names without a row
  2. Component registry    PHASE6_ATOMIC_COMPONENT_REGISTRY.md, §2 table rows "| L2-NN |"
  3. Internal atom index   PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md, rows "| **L2-NNx ..."
  4. Seed                  <ms_root>/cowork_research_methods_comparison_l2_2026_12_02.md, rows "| T<n> |"
  Second batch (2026-12-02, the sitting booted on entry 1433):
  5. Protocol              PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md, §3 rows "| S<n> |" (evaluation
                           strata) and §4 rows "| C<n> |" (comparisons)
  6. Blind spots           BLIND_SPOTS_AND_DERISKING_SPECIFICATION.md, §3 rows "| **BS-<n>** |"
  7. Contracts             PHASE6_BUNDLE_AND_DEPENDENCY_MAP.md, §2 rows "| I-<nn> ... |"
  8. Method profile        PHASE6_PR0_BAROQUE_FUNCTIONAL_PROFILE_2026_11_19.md, its "Profile ID" line
  9. Corpus register       PHASE6_NEW_CORPUS_CANDIDATE_REGISTER_2026_11_19.md: §2 rows NC-<nn>, §3 rows
                           PM-<nn>, §4 exclusion rows (by the name in bold), and the paper examples of its
                           "November 30" section (by link text)
 10. Research inventory    RESEARCH_TOPICALITY_INVENTORY.md: only rows whose source cell names Antigravity
                           itself as author (the research's own proposals); its rows for papers are
                           sources, not proposals, and are not entries
 11. Owner decisions       every PX0_OWNER_DECISION_*.md (stage them all), its heading
                           "# P-X0 Owner Decision — <identifier>: <title>"

Source 12, new items (Ruling 2 of the sorting-procedure record: a file batch's new items are "added to the
ledger as each is read"; form settled 2026-12-05 by the sitting booted on entry 1447, Ruling 1 of
records/cowork/rulings/cowork_rulings_2026_12_05_file_batches_check_sitting.md): every row of a table whose
header row begins "| New item |", inside a "## Batch" section of reading_pass/research_sorting.md. Its first
cell is the identifier N-<n> (N-1 to N-219 are the numbering of the merged list of new items Codex drafted; N-220
was added by the user's ruling "A" of 2026-12-05, 21:22, for a point that list does not name, Ruling 1 of
records/cowork/rulings/cowork_rulings_2026_12_05_file_26_point_sitting.md; numbers from N-221 on are
given in order to new items found by the re-check of the research sorting, by the user's ruling "A" of
2026-12-10, 08:18, in records/cowork/rulings/cowork_rulings_log.md), its third cell the research file and
line in backticks.
(Former wording of the sentence, kept: "Its first cell is the identifier N-<n> (the numbering of the merged list
of new items Codex drafted), its third cell the research file and line in backticks.")
(Former wording of the parenthesis's end, kept, 2026-12-10: "; any further number needs the user's ruling the
same way)".) It STOPS if an identifier is given twice, if the file is not tracked
by the research repository or not named on that section's "## Batch" heading, or if the line is past the
end of the file (stage every such file).

Coverage section (Ruling 2 of records/cowork/rulings/cowork_rulings_2026_12_03_sorting_procedure_sitting.md;
added 2026-12-03 by the sitting booted on entry 1435): every file the research repository tracks
(read from <research_root>/.git/index, stage it) that is not a paper, marked "indexed" (one of the
sources above), "sorted" (named in backticks on a "## Batch" heading of
<ms_root>/reading_pass/research_sorting.md, stage it) or "not yet covered", with the counts.
A paper is every file under external_documents/ and all_extracted/ (the research-protection
record's two folders of papers and their extracted texts), and every .pdf or .png elsewhere (a
paper, or the image of a paper's page) [reading]; every other tracked file counts, a paper's text
in a .txt included, until a batch says what it is. It STOPS if the index is not version 2, if a
source is not tracked, or if a batch heading names a file the repository does not track.

It STOPS (exit 2) if an identifier is defined twice within one source, or if an identifier
of a family it defines (P-, L2-, C<n>, S<n>, BS-<n>, I-<nn>, NC-<nn>, PM-<nn>) is named in any
research source read and has no defining row, or if a source's expected rows are absent.
Identifiers of other families named in sources 1-3 (comparisons C<n>, blind-spot
diagnostics BS-<n>, contracts I-<nn>, owner decisions OD<n>, method profiles such as P-R0-CBP0) are listed as defined
elsewhere: they are the next batch's input, never silently dropped.
"""
import hashlib, os, re, sys

MAP = "PHASE6_LEGAL_ASSEMBLY_GRAPH.md"
REG = "PHASE6_ATOMIC_COMPONENT_REGISTRY.md"
ATOM = "PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md"
SEED = "cowork_research_methods_comparison_l2_2026_12_02.md"
PROT = "PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md"
BLIND = "BLIND_SPOTS_AND_DERISKING_SPECIFICATION.md"
BUND = "PHASE6_BUNDLE_AND_DEPENDENCY_MAP.md"
PROF = "PHASE6_PR0_BAROQUE_FUNCTIONAL_PROFILE_2026_11_19.md"
CORP = "PHASE6_NEW_CORPUS_CANDIDATE_REGISTER_2026_11_19.md"
INV = "RESEARCH_TOPICALITY_INVENTORY.md"
RECON = "PHASE6_CORPUS_DISCOVERY_RECONCILIATION_2026_11_20.md"
RESEARCH = (MAP, REG, ATOM, PROT, BLIND, BUND, PROF, CORP, INV)

P_ID = re.compile(r"\bP-[A-Z]{1,4}[0-9]?\b")
L_ID = re.compile(r"\bL2-[0-9]{2}(?:[a-z](?:/[a-z])?)?\b")
DEFINED_FAMILIES = (P_ID, L_ID, re.compile(r"\bC[0-9]\b"), re.compile(r"\bS[0-9]\b"),
                    re.compile(r"\bBS-[0-9]+\b"), re.compile(r"\bI-[0-9]{2}\b"),
                    re.compile(r"\bNC-[0-9]{2}\b"), re.compile(r"\bPM-[0-9]{2}\b"),
                    re.compile(r"\bOD-[0-9]\b"), re.compile(r"\bO-1\b"))
OTHER = {"comparison": re.compile(r"\bC[0-9]{1,2}\b"),
         "blind-spot diagnostic": re.compile(r"\bBS-[0-9]+\b"),
         "contract": re.compile(r"\bI-[0-9]{2}\b"),
         "owner decision": re.compile(r"\bOD[0-9]\b"),
         "method profile": re.compile(r"\bP-[A-Z]{1,4}[0-9]-[A-Z]+[0-9]\b")}


class Stop(Exception):
    pass


def lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def clean(s, n=90):
    s = re.sub(r"\*\*|`", "", s).strip()
    s = s.replace("|", "/")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def build(rroot, mroot):
    entries, seen = [], {}

    def add(eid, kind, title, src, ln):
        key = (src, eid)
        if key in seen:
            raise Stop(f"{eid} defined twice in {src} (lines {seen[key]} and {ln})")
        seen[key] = ln
        entries.append({"id": eid, "kind": kind, "title": title, "where": f"{src}:{ln}"})

    # 1. method map, §4 table
    ml = lines(os.path.join(rroot, MAP))
    in4 = False
    for i, l in enumerate(ml, 1):
        if l.startswith("## "):
            in4 = l.startswith("## 4.")
        if in4 and l.startswith("| P-"):
            c = cells(l)
            for eid in P_ID.findall(c[0]):
                add(eid, "method", clean(c[1]), MAP, i)
    # 1b. method map, "### Composite rule": combinations it names without a §4 row
    inc = False
    for i, l in enumerate(ml, 1):
        if l.startswith("#"):
            inc = l.startswith("### Composite rule")
            continue
        if inc:
            for eid in P_ID.findall(l):
                if eid not in {e["id"] for e in entries}:
                    add(eid, "proposed combination", "named by the composite rule; a path only once tested",
                        MAP, i)
    # 2. component registry, §2 table
    rl = lines(os.path.join(rroot, REG))
    in2 = False
    for i, l in enumerate(rl, 1):
        if l.startswith("## "):
            in2 = l.startswith("## 2.")
        if in2 and re.match(r"\| L2-[0-9]{2} \|", l):
            c = cells(l)
            add(c[0], "building block", clean(c[1]), REG, i)
    # 3. atom index
    al = lines(os.path.join(rroot, ATOM))
    for i, l in enumerate(al, 1):
        m = re.match(r"\| \*\*(L2-[0-9]{2}[a-z](?:/[a-z])?)\b(.*?)\*\* \|", l)
        if m:
            title = clean(m.group(2).lstrip(" —-")) or "interaction"
            add(m.group(1), "internal part", title, ATOM, i)
    # 4. seed
    sl = lines(os.path.join(mroot, SEED))
    for i, l in enumerate(sl, 1):
        m = re.match(r"\| \*{0,2}(T[0-9]{1,2})\*{0,2} \|", l)
        if m:
            add(m.group(1), "comparison row (seed)", clean(cells(l)[1]), SEED, i)

    def section_rows(ls, head, rx):
        cur = False
        for i, l in enumerate(ls, 1):
            if l.startswith("## "):
                cur = l.startswith(head)
            if cur:
                m = re.match(rx, l)
                if m:
                    yield i, m, l

    def need(n, what):
        if n == 0:
            raise Stop(f"no rows found for {what}: the source's form has changed")

    src = {name: lines(os.path.join(rroot, name)) for name in (PROT, BLIND, BUND, PROF, CORP, INV)}
    # 5. protocol: strata (§3) and comparisons (§4)
    n = 0
    for i, m, l in section_rows(src[PROT], "## 3.", r"\| (S[0-9]) \|"):
        c = cells(l); add(m.group(1), "evaluation stratum", clean(c[1] + " — " + c[2]), PROT, i); n += 1
    need(n, "strata")
    n = 0
    for i, m, l in section_rows(src[PROT], "## 4.", r"\| (C[0-9]) \|"):
        c = cells(l); add(m.group(1), "comparison", clean(c[1]), PROT, i); n += 1
    need(n, "comparisons")
    # 6. blind spots, §3 register
    n = 0
    for i, m, l in section_rows(src[BLIND], "## 3.", r"\| \*\*(BS-[0-9]+)\*\* \|"):
        c = cells(l); add(m.group(1), "blind spot", clean(c[2] + " — " + c[3]), BLIND, i); n += 1
    need(n, "blind spots")
    # 7. interface contracts, §2
    n = 0
    for i, m, l in section_rows(src[BUND], "## 2.", r"\| (I-[0-9]{2}) ([^|]*)\|"):
        add(m.group(1), "interface contract", clean(m.group(2).strip()), BUND, i); n += 1
    need(n, "interface contracts")
    # 8. method profile
    n = 0
    for i, l in enumerate(src[PROF], 1):
        m = re.match(r"\*\*Profile ID:\*\* `(P-[A-Z0-9]+-[A-Z0-9]+)`", l)
        if m:
            name = next((re.sub(r"\*\*Display name:\*\*", "", x).strip() for x in src[PROF]
                         if x.startswith("**Display name:**")), "")
            add(m.group(1), "method profile", clean(name), PROF, i); n += 1
    need(n, "method profile")
    # 9. corpus candidate register
    cl = src[CORP]
    n = 0
    for i, m, l in section_rows(cl, "## 2.", r"\| (NC-[0-9]{2}) \|"):
        t = re.match(r"\*\*(.+?)\*\*", cells(l)[1]); add(m.group(1), "corpus candidate",
                                                       clean(t.group(1) if t else cells(l)[1]), CORP, i); n += 1
    need(n, "corpus candidates")
    n = 0
    for i, m, l in section_rows(cl, "## 3.", r"\| (PM-[0-9]{2}) \|"):
        t = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", cells(l)[1])
        add(m.group(1), "paper micro-case lead", clean(t), CORP, i); n += 1
    need(n, "paper micro-case leads")
    n = 0
    for i, m, l in section_rows(cl, "## 4.", r"\| \*\*(.+?)\*\* \|"):
        add(m.group(1), "excluded corpus candidate", clean(cells(l)[1]), CORP, i); n += 1
    need(n, "excluded corpus candidates")
    n = 0
    for i, m, l in section_rows(cl, "## November 30", r"\[([^]]+)\]\([^)]*\)"):
        add(m.group(1), "paper example lead", clean(l[m.end():].lstrip(" ,.")), CORP, i); n += 1
    need(n, "paper example leads")
    # 10. research inventory: the research's own proposals only
    n = 0
    for i, l in enumerate(src[INV], 1):
        if l.startswith("|") and re.search(r"\| Antigravity \(", l):
            c = cells(l)
            t = re.search(r"`([^`]+)`", c[1]); title = re.sub(r"\s*\(`[^`]*`\)", "", c[1])
            add(t.group(1) if t else clean(title), "proposal named in the research inventory",
                clean(title + " — " + c[0]), INV, i); n += 1
    need(n, "the inventory's own proposals")
    # 11. owner decisions
    n = 0
    odfiles = sorted(f for f in os.listdir(rroot) if f.startswith("PX0_OWNER_DECISION_") and f.endswith(".md"))
    for f in odfiles:
        ls = lines(os.path.join(rroot, f))
        m = re.match(r"# P-X0 Owner Decision — (O-?D?-?[0-9][a-z]?): (.+)$", ls[0])
        if not m:
            raise Stop(f"{f}: heading not in the expected form")
        add(m.group(1), "owner decision", clean(m.group(2)), f, 1); n += 1
        src[f] = ls
    need(n, "owner decisions")

    # completeness: every identifier of a defined family named in any research source is defined
    defined = {e["id"] for e in entries}
    missing, others = {}, {}
    read = ((MAP, ml), (REG, rl), (ATOM, al)) + tuple((k, v) for k, v in src.items())
    for s_, ls in read:
        for i, l in enumerate(ls, 1):
            for rx in DEFINED_FAMILIES:
                for eid in rx.findall(l):
                    if eid not in defined and not any(re.fullmatch(re.escape(eid) + "[a-z]", d) for d in defined):
                        missing.setdefault(eid, f"{s_}:{i}")
            for fam, rx in OTHER.items():
                for eid in rx.findall(l):
                    if eid not in defined:
                        others.setdefault((fam, eid), f"{s_}:{i}")
    return entries, missing, others, read, sl


SORTING = os.path.join("reading_pass", "research_sorting.md")
PAPER_DIRS = ("external_documents/", "all_extracted/")
PAPER_EXT = (".pdf", ".png")


def tracked_files(rroot):
    """Paths in the research repository's git index (version 2), in index order."""
    with open(os.path.join(rroot, ".git", "index"), "rb") as f:
        d = f.read()
    if d[:4] != b"DIRC":
        raise Stop("the research repository's .git/index is not a git index")
    ver, n = int.from_bytes(d[4:8], "big"), int.from_bytes(d[8:12], "big")
    if ver != 2:
        raise Stop(f"git index version {ver}; this script reads version 2 only")
    p, paths = 12, []
    for _ in range(n):
        e = d.index(b"\0", p + 62)
        s = d[p + 62:e].decode("utf-8")
        paths.append(s)
        p += (62 + len(s) + 8) // 8 * 8
    return paths


def coverage(rroot, mroot):
    paths = tracked_files(rroot)
    tracked = set(paths)
    indexed = set(RESEARCH) | {f for f in paths if "/" not in f and f.startswith("PX0_OWNER_DECISION_")
                               and f.endswith(".md")}
    absent = sorted(indexed - tracked)
    if absent:
        raise Stop(f"ledger sources not tracked by the research repository: {absent}")
    sorted_, sl = {}, lines(os.path.join(mroot, SORTING))
    pre = "c:/s/ms-antigravity/"
    newitems, heading, intable = [], set(), False
    for i, l in enumerate(sl, 1):
        if l.startswith("## "):
            heading = {n.replace("\\", "/") for n in re.findall(r"`([^`]+)`", l)} if l.startswith("## Batch") else None
            intable = False
        if heading is not None and l.startswith("| New item |"):
            intable = True
            continue
        if intable and not l.startswith("|"):
            intable = False
        if intable and not l.startswith("|---"):
            c = cells(l)
            if not re.fullmatch(r"N-[0-9]+", c[0]):
                raise Stop(f"{SORTING}:{i}: a new-item row whose identifier is not N-<n>: {c[0]}")
            m = re.fullmatch(r"`([^`:]+):([0-9]+)`", c[2])
            if not m:
                raise Stop(f"{SORTING}:{i}: {c[0]} gives no `file:line`")
            f_, ln = m.group(1), int(m.group(2))
            if f_ not in tracked:
                raise Stop(f"{SORTING}:{i}: {c[0]} names {f_}, which the research repository does not track")
            if f_ not in heading:
                raise Stop(f"{SORTING}:{i}: {c[0]} names {f_}, which its batch heading does not name")
            if ln > len(lines(os.path.join(rroot, f_))):
                raise Stop(f"{SORTING}:{i}: {c[0]}: line {ln} is past the end of {f_}")
            newitems.append({"id": c[0], "kind": "new item, from a file batch", "title": clean(c[1]),
                             "where": f"{f_}:{ln}"})
        if l.startswith("## Batch"):
            for name in re.findall(r"`([^`]+)`", l):
                nm = name.replace("\\", "/")
                if nm.lower().startswith(pre):
                    nm = nm[len(pre):]
                if nm in tracked:
                    sorted_.setdefault(nm, f"{SORTING.replace(os.sep, '/')}:{i}")
                elif not os.path.isfile(os.path.join(mroot, nm)):
                    raise Stop(f"batch heading at {SORTING}:{i} names {name}: neither tracked by the research "
                               "repository nor a staged file of ours")
    rows, papers = [], 0
    for f in sorted(paths):
        if f.startswith(PAPER_DIRS) or f.lower().endswith(PAPER_EXT):
            papers += 1
            continue
        st = "indexed" if f in indexed else ("sorted" if f in sorted_ else "not yet covered")
        rows.append((f, os.path.splitext(f)[1] or os.path.basename(f), st, sorted_.get(f, "")))
    return len(paths), papers, rows, newitems


def main():
    rroot, mroot, out = sys.argv[1:4]
    try:
        entries, missing, others, srcs, sl = build(rroot, mroot)
        ntracked, npapers, cov, newitems = coverage(rroot, mroot)
        ids = {e["id"] for e in entries}
        for e in newitems:
            if e["id"] in ids:
                raise Stop(f"new item {e['id']} is given twice, or as an identifier the ledger already holds")
            ids.add(e["id"])
        entries = entries + newitems
    except Stop as e:
        print("STOP:", e); sys.exit(2)
    w = []
    w.append("# Ledger of what the external research proposes — generated")
    w.append("")
    w.append("> Generated by `reading_pass/tools/gen_research_ledger.py`; do not edit the entry table by hand, rerun the")
    w.append("> script. Step 2 of `cowork_research_placement_procedure_2026_12_02.md`. Every entry starts **Not yet sorted**;")
    w.append("> its class and destinations are filled by the sorting step (§3 of the procedure), in the sorting file beside")
    w.append("> this one, never here. A missing identifier stops the script.")
    w.append("")
    w.append("## Sources read, with their SHA-256")
    w.append("")
    for name in RESEARCH + tuple(sorted(f for f in os.listdir(rroot) if f.startswith("PX0_OWNER_DECISION_"))):
        w.append(f"- `C:\\s\\ms-antigravity\\{name}` `{sha256(os.path.join(rroot, name))}`")
    w.append(f"- `C:\\s\\MS\\{SEED}` `{sha256(os.path.join(mroot, SEED))}`")
    w.append("")
    w.append("## Notes on the sources")
    w.append("")
    corp = lines(os.path.join(rroot, CORP))
    st = next((i for i, l in enumerate(corp, 1) if RECON in l and "superseded" in l), None)
    if st is None:
        raise SystemExit("STOP: the corpus register no longer names its superseding reconciliation file")
    w.append(f"- The corpus register's status line (`{CORP}:{st}`) says the dispositions of some of its")
    w.append(f"  candidates are superseded by `{RECON}`, not read here. The sorting step reads it for those rows.")
    w.append(f"- `{INV}`: its rows for papers are sources, not proposals, and are not entries; they are where step 6")
    w.append("  of the procedure traces a claim. Only its rows naming Antigravity itself as author are entries.")
    w.append("  [reading of the procedure's §0 list by the sitting booted on entry 1433, open to the user's correction]")
    w.append("- Research files that none of the sources above indexes are listed under \"Coverage of the research files\"")
    w.append("  below, each counted as unsorted until a batch of the sorting file covers it (Ruling 2 of")
    w.append("  `records/cowork/rulings/cowork_rulings_2026_12_03_sorting_procedure_sitting.md`).")
    w.append("")
    kinds = {}
    for e in entries:
        kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
    w.append("## Counts")
    w.append("")
    for k, n in kinds.items():
        w.append(f"- {k}: {n}")
    w.append(f"- total entries: {len(entries)}; not yet sorted: {len(entries)}")
    w.append("")
    w.append("## Entries")
    w.append("")
    w.append("| Identifier | Kind | Title as the index gives it | Stated at | Class | Destinations |")
    w.append("|---|---|---|---|---|---|")
    for e in entries:
        w.append(f"| {e['id']} | {e['kind']} | {e['title']} | `{e['where']}` | Not yet sorted | |")
    w.append("")
    w.append("## Identifiers of other families named in these indexes, defined elsewhere")
    w.append("")
    w.append("Not entries yet: each is the next batch's input. First place named is given.")
    w.append("")
    w.append("| Family | Identifier | First named at |")
    w.append("|---|---|---|")
    for (fam, eid), where in sorted(others.items()):
        w.append(f"| {fam} | {eid} | `{where}` |")
    if not others:
        w.append("| (none) | | |")
    w.append("")
    w.append("## Coverage of the research files")
    w.append("")
    head = open(os.path.join(rroot, ".git", "HEAD"), encoding="utf-8").read().strip()
    w.append(f"The research repository's tracked files, read from its `.git/index` (SHA-256 "
             f"`{sha256(os.path.join(rroot, '.git', 'index'))}`; `.git/HEAD`: `{head}`). A file the")
    w.append("repository does not track is not listed (`temp_pdfs/large_dump.txt`, left out of git by Ruling 1 of")
    w.append("`records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`, and any file added")
    w.append("since the index was last written).")
    w.append("")
    w.append("Papers, not listed: every file under `external_documents/` and `all_extracted/` (that record's papers and")
    w.append("their extracted texts) and every `.pdf` or `.png` elsewhere (a paper, or the image of a paper's page)")
    w.append("[reading by the sitting booted on entry 1435, open to the user's correction]. Every other tracked file is")
    w.append("listed, a paper's text kept as `.txt` outside those folders included, until a batch says what it is.")
    w.append("**indexed**: one of the sources above; **sorted**: named on a batch heading of")
    w.append("`reading_pass/research_sorting.md`; **not yet covered**: neither, and counted as unsorted at the gate of")
    w.append("the procedure's step 5.")
    w.append("")
    cc = {}
    for _, _, st, _ in cov:
        cc[st] = cc.get(st, 0) + 1
    w.append(f"- tracked files: {ntracked}; papers, not listed: {npapers}; research files listed: {len(cov)}")
    for st in ("indexed", "sorted", "not yet covered"):
        w.append(f"- {st}: {cc.get(st, 0)}")
    w.append("")
    w.append("| Research file | Kind | Coverage | Batch heading at |")
    w.append("|---|---|---|---|")
    for f, kind, st, at in cov:
        w.append(f"| `{f}` | {kind} | {st} | {('`' + at + '`') if at else ''} |")
    w.append("")
    if missing:
        w.append("## STOP: identifiers named but with no defining row")
        w.append("")
        for eid, where in sorted(missing.items()):
            w.append(f"- {eid} at `{where}`")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(w) + "\n")
    print("entries", len(entries), kinds, "others", len(others), "missing", len(missing))
    print("coverage: tracked", ntracked, "papers", npapers, "listed", len(cov), cc)
    if missing:
        print("STOP: undefined", sorted(missing)); sys.exit(2)


if __name__ == "__main__":
    main()
