#!/usr/bin/env python3
"""The edits of the ruling of 2026-12-14, 22:39 (the rulings log): *value* for *figure* where it names a
number, *works out* for the one verb; generated from the inventory, never typed by hand.

Reads figure_inventory_sorted.tsv (its first line names the commit the inventory was read at) and the
files it names under a base folder holding their text at that commit, and writes the edits section
of an edit list in the format of tools/audit/stretch_verify/apply_edit_list.py (its docstring, THE
EDIT-LIST FORMAT IT READS).

Which rows are edited (the ruling's words: "on every row the inventory sorts as *number*, *figure*
becomes *value* and *figures* becomes *values*, the rest of each sentence unchanged, except a row
standing inside a former wording kept in the text, which stays as written; *"figures out"* at
`ARCHITECTURE.md` line 7408 becomes *"works out"*"):
  - every row sorted "number", except the rows in KEPT below;
  - the row sorted "verb" (F0021), whose "figures" before " out" becomes "works".
KEPT, settled by the writer at the files (records/cowork/progress.md, Next item 1):
  - the rows inside FRAMEWORK.md's Appendix B, from its heading "# APPENDIX B" to the end of the file:
    the first-stage draft, kept whole, whose banner says it is never edited and not corrected.
No other number row stands inside a former wording kept in the text (settled row by row; see the
edit list's section 1).

Per-row words (optional fourth argument, a wordings file, figure_ruled_wordings.tsv): the ruling of
2026-12-15, 08:58 (the rulings log, B) puts *measured value(s)* on 27 rows, with the word order changed
on some; each such row's line gets, in place of its bare token, the file's "new" text for its "old"
text, which must stand once on the row's line and hold the row's token. A key not of the inventory
(S1, S2) is an edit outside the ruling of words, a staleness fix (the user's ruling of 2026-09-22), placed
by its file and line the same way. Rows not in the wordings file keep the ruling of 2026-12-14, 22:39.

Anchors: each edit's current text is the whole line or lines holding its rows, widened by whole lines
until it occurs exactly once in the file; on a line longer than LONG characters, each row gets its
own clause, the text between the nearest "; " before and after the token, widened by characters to
the next "; " until it occurs exactly once. Rows on lines whose anchors would overlap share one edit.

Checks made here (each a STOP, exit 1): every row's token stands at its line and column; every
current text occurs exactly once in its file before any edit; every edited row is covered by exactly
one edit; no two edits of one file overlap; every wordings key is an edited row of the inventory, at
its file and line, or a staleness key; every old text stands once on its line and holds its row's
token; no two changes on one line overlap.

Run: python3 -I figure_edit_list_gen.py <sorted tsv> <base folder> <out file> [<wordings tsv>]
"""
import sys

LONG = 2000
RULING = "the rulings log, 2026-12-14, 22:39"
RULING_ROWS = "the rulings log, 2026-12-15, 08:58, B"
RULING_STALE = "a stale citation, fixed under the user's ruling of 2026-09-22"


def stop(msg):
    print("STOP: " + msg)
    sys.exit(1)


def main():
    tsv, base, outp = sys.argv[1:4]
    lines = open(tsv, encoding="utf-8").read().rstrip("\n").split("\n")
    commit = lines[0]
    cols = lines[1].split("\t")
    rows = [dict(zip(cols, l.split("\t", len(cols) - 1))) for l in lines[2:]]
    words = {}
    if len(sys.argv) > 4:
        wl = open(sys.argv[4], encoding="utf-8").read().rstrip("\n").split("\n")
        wc = wl[1].split("\t")
        for l in wl[2:]:
            w = dict(zip(wc, l.split("\t")))
            if len(w) != len(wc) or w["key"] in words:
                stop(f"wordings: a malformed or repeated line {l[:40]!r}")
            w["line"] = int(w["line"])
            words[w["key"]] = w
    byid = {r["id"]: r for r in rows}
    for k, w in words.items():
        if k in byid:
            r = byid[k]
            if r["sense"] != "number" or r["file"] != w["file"] or int(r["line"]) != w["line"]:
                stop(f"wordings: {k} is not a number row at {w['file']}:{w['line']}")
        elif not k.startswith("S"):
            stop(f"wordings: {k} is no row of the inventory and no staleness key")
    texts = {}

    def text(f):
        if f not in texts:
            raw = open(base + "/" + f, "rb").read()
            if b"\r" in raw:
                stop(f"{f}: a carriage return in the base copy")
            texts[f] = raw.decode("utf-8")
        return texts[f]

    edit_rows, kept = [], []
    for r in rows:
        if r["sense"] not in ("number", "verb"):
            continue
        f, n, c, tok = r["file"], int(r["line"]), int(r["col"]), r["token"]
        L = text(f).split("\n")
        if L[n - 1][c - 1:c - 1 + len(tok)] != tok:
            stop(f"{r['id']}: token {tok!r} not at {f}:{n}:{c}")
        if f == "FRAMEWORK.md":
            appb = next(i for i, l in enumerate(L, 1) if l.startswith("# APPENDIX B"))
            if n >= appb:
                kept.append((r["id"], n))
                continue
        if r["id"] in words:
            w = words[r["id"]]
            i = L[n - 1].find(w["old"])
            if L[n - 1].count(w["old"]) != 1 or not (i <= c - 1 and c - 1 + len(tok) <= i + len(w["old"])):
                stop(f"{r['id']}: its old text does not stand once on its line holding the token")
            edit_rows.append({"id": r["id"], "file": f, "line": n, "col": i + 1, "tok": w["old"], "new": w["new"],
                              "kind": "rows"})
            continue
        if r["sense"] == "verb":
            if tok != "figures" or not L[n - 1][c - 1:].startswith("figures out"):
                stop(f"{r['id']}: the verb row is not 'figures out'")
            new = "works"
        else:
            new = {"figure": "value", "figures": "values"}.get(tok) or stop(f"{r['id']}: token {tok!r}")
        edit_rows.append({"id": r["id"], "file": f, "line": n, "col": c, "tok": tok, "new": new, "kind": "bare"})
    if [k for k in words if k in byid and k not in [e["id"] for e in edit_rows]]:
        stop("wordings: a key names a row that is not edited")
    for k, w in words.items():
        if k in byid:
            continue
        L = text(w["file"]).split("\n")
        i = L[w["line"] - 1].find(w["old"])
        if L[w["line"] - 1].count(w["old"]) != 1:
            stop(f"{k}: its old text does not stand once on its line")
        edit_rows.append({"id": k, "file": w["file"], "line": w["line"], "col": i + 1, "tok": w["old"],
                          "new": w["new"], "kind": "stale"})
    perline = {}
    for e in edit_rows:
        perline.setdefault((e["file"], e["line"]), []).append((e["col"], e["col"] + len(e["tok"])))
    for k, v in perline.items():
        v.sort()
        if any(b[0] < a[1] for a, b in zip(v, v[1:])):
            stop(f"{k}: two changes on one line overlap")

    # Spans in character offsets of the file's text.
    spans = {}
    for e in edit_rows:
        t = text(e["file"])
        L = t.split("\n")
        starts = [0]
        for l in L:
            starts.append(starts[-1] + len(l) + 1)
        e["pos"] = starts[e["line"] - 1] + e["col"] - 1
        if len(L[e["line"] - 1]) > LONG:
            ls, le = starts[e["line"] - 1], starts[e["line"] - 1] + len(L[e["line"] - 1])
            a = t.rfind("; ", ls, e["pos"])
            a = ls if a < 0 else a + 2
            b = t.find("; ", e["pos"], le)
            b = le if b < 0 else b
            while t.count(t[a:b]) != 1:
                nb = t.find("; ", b + 2, le)
                b = le if nb < 0 else nb
            span = (a, b)
        else:
            span = (starts[e["line"] - 1], starts[e["line"]] - 1)
        spans.setdefault(e["file"], []).append([span[0], span[1], [e]])

    def widen(t, a, b):
        # by whole lines, downward first, then upward, until unique
        while t.count(t[a:b]) != 1:
            nb = t.find("\n", b + 1)
            if b < len(t) and nb > 0:
                b = nb
            else:
                a = t.rfind("\n", 0, a - 1) + 1
        return a, b

    edits = []
    for f in sorted(spans, key=lambda f: [r["file"] for r in rows].index(f)):
        t = text(f)
        sp = sorted(spans[f], key=lambda s: (s[0], s[1]))
        changed = True
        while changed:
            changed = False
            merged = []
            for s in sorted(sp, key=lambda s: (s[0], s[1])):
                if merged and s[0] <= merged[-1][1]:
                    merged[-1][1] = max(merged[-1][1], s[1])
                    merged[-1][2] += s[2]
                    changed = True
                else:
                    merged.append(s)
            sp = []
            for a, b, es in merged:
                na, nb = widen(t, a, b) if es and len(t.split("\n")[es[0]["line"] - 1]) <= LONG else (a, b)
                if (na, nb) != (a, b):
                    changed = True
                sp.append([na, nb, es])
        for a, b, es in sp:
            cur = t[a:b]
            if t.count(cur) != 1:
                stop(f"{f}: an anchor at offset {a} occurs {t.count(cur)} times")
            new = cur
            for e in sorted(es, key=lambda e: -e["pos"]):
                k = e["pos"] - a
                new = new[:k] + e["new"] + new[k + len(e["tok"]):]
            edits.append((f, t[:a].count("\n") + 1, cur, new, sorted(es, key=lambda e: e["pos"])))

    covered = [e["id"] for ed in edits for e in ed[4]]
    if sorted(covered) != sorted(e["id"] for e in edit_rows) or len(set(covered)) != len(covered):
        stop("the edits do not cover every edited row exactly once")
    for f in spans:
        ends = sorted((text(f).find(ed[2]), text(f).find(ed[2]) + len(ed[2])) for ed in edits if ed[0] == f)
        for (a1, b1), (a2, b2) in zip(ends, ends[1:]):
            if a2 < b1:
                stop(f"{f}: two edits overlap")

    out = []
    for i, (f, n, cur, new, es) in enumerate(edits, 1):
        ids = ", ".join(e["id"] for e in es)
        what = "; ".join(f"*{e['tok']}* → *{e['new']}*" + (" (the verb *figures out*)" if e["new"] == "works" else "")
                         for e in es)
        span = f"line {n}" if cur.count("\n") == 0 else f"lines {n} to {n + cur.count(chr(10))}"
        kinds = {e["kind"] for e in es}
        rul = "; ".join(x for k, x in (("bare", RULING), ("rows", RULING_ROWS), ("stale", RULING_STALE)) if k in kinds) + "; documentation only"
        out.append(f"### Edit {i} — `{f}` {span}: {what} ({ids}; {rul})\n")
        out.append(f"**File:** `{f}`\n")
        out.append("Current text:\n")
        out.append("````\n" + cur + "\n````\n")
        out.append("New text:\n")
        out.append("````\n" + new + "\n````\n")
    open(outp, "w", encoding="utf-8", newline="\n").write("\n".join(out))
    nf = {}
    for ed in edits:
        nf[ed[0]] = nf.get(ed[0], 0) + 1
    nk = {k: sum(e["kind"] == k for e in edit_rows) for k in ("bare", "rows", "stale")}
    print(f"{commit}; rows edited {nk['bare'] + nk['rows']} ({nk['bare']} bare, {nk['rows']} with ruled words), "
          f"staleness edits {nk['stale']}, kept {len(kept)} {kept}; edits {len(edits)}")
    for f, k in nf.items():
        print(f"  {f}: {k} edits, rows {sum(len(ed[4]) for ed in edits if ed[0] == f)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
