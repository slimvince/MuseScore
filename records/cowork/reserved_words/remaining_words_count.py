#!/usr/bin/env python3
"""R-8's count: the bare uses of the nineteen remaining words of the known-collisions list, per
specification file, UNSORTED BY SENSE.

Ruled by R-8 (alternative B) of `cowork_measurement_design_phase_retrospective_2026_12_15.md`,
ratified 2026-12-15, 18:52 (the rulings log): before any further word of the OI-229 cleanup is
chosen, each remaining word is counted in the six specification files, so that the user chooses
which words and which files with the counts in hand. Sorting by sense is the costly step and is
not done here. The single-word predecessor of this script is `figure_inventory.py` beside it.

The words are those of `docs/rules/conventions.md` lines 50 to 59 other than *figure*.

Every rule below is a rule of the text's FORM, never of meaning:

  FORMS     Each word is counted in the forms listed in FORMS (its singular and its -s form; for
            *sharpen*, whose collided sense is a verb, also -ed, -ing and -ings). A token matches
            whole-word and case-insensitively. Other inflections (scored, measured, rooted, ...)
            and longer words (keyboard, partial, restore, model, ...) are not counted.
  CODE      A token inside an inline code span (between a pair of backticks on its line) is
            not bare: it is a code identifier, a path or a quoted name, a named LATER decision of
            Ruling 30 (conventions.md lines 94 to 100). The files hold no fenced code blocks
            (checked at the six blobs counted on 2026-12-15).
  JOINED    A token joined to a letter, digit or underscore by a hyphen, an underscore, a
            slash or a dot on either side is not bare (tie-break, root-position, file_stem).
  QUALIFIED A token directly preceded by a qualifier conventions.md lines 61 to 76 names for that
            word (QUALIFIERS), or directly followed by one (dynamic programming), is not bare.
  BARE      Every other matching token.

Run from a folder holding the six files (staged copies proved equal to their blobs, or a checkout):
    python3 remaining_words_count.py <folder> [--appendix-b-line N] [--detail WORD FILE]
    python3 remaining_words_count.py <folder> --appendix-b-line N --sample K SEED
    python3 remaining_words_count.py <folder> --appendix-b-line N --shares SORTED.tsv
Prints each file's git blob hash, then the tables, in Markdown. --detail prints, for one word and
one file, the line number and class of every matching token: the form the hand check is done on.

The sample (question 1, alternative A, of `ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md`,
ruled 2026-12-15, 19:15, the rulings log). --sample draws, for each word in WORDS order, K of its
bare uses outside Appendix B (all of them where there are no more than K), uniformly from the pool
of all six files, with one random.Random(SEED) in that order, so the same SEED gives the same draw.
It prints a tab-separated table (id, word, file, line, form, sense left empty) to stdout and, to
stderr, the text around each drawn use for the reader who sorts it. The reader fills the sense
column with one code per row:
  M  the musical sense, which the bare word carries (conforms);
  V  a non-musical sense the convention lets stand bare: the verb "to measure"
     (conventions.md lines 64 to 65);
  N  a non-musical sense that the convention says must be qualified.
and fills the kept column, for an N row only, with F where the use stands inside a kept former
wording (*"(was: …)"*) and Q where it stands inside quotation marks (a ruling's or a source's
words); such a use is not edited by the cleanup. A use whose standing the text around it does not
show is left empty.
--shares reads that filled table and prints, per word, the bare uses, the sample's counts, the
share sorted N with its 95% Wilson score range, and the estimated number of N uses in the six files
(the share times the bare uses, with the range times the bare uses). Where the sample is the whole
pool the share is exact and carries no range. The Wilson range leaves out the finite-population
correction, so for a pool of a few tens it is wider than needed. The row of all words gives the sum
of the estimates and, as its range, the sum of the per-word range ends: a conservative range.
"""
import hashlib
import math
import os
import random
import re
import sys

SPECS = [
    "FRAMEWORK.md",
    "cowork_derived_specification_l0_l1_2026_09_03.md",
    "cowork_derived_specification_l2_2026_10_10.md",
    "cowork_derived_specification_l3_2026_11_08.md",
    "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
    "cowork_derived_specification_measurement_design_2026_12_09.md",
]
SHORT = {"FRAMEWORK.md": "FRAMEWORK", SPECS[1]: "L0/L1", SPECS[2]: "L2", SPECS[3]: "L3",
         SPECS[4]: "voice-leading axis", SPECS[5]: "measurement design"}

# conventions.md lines 50 to 59, in its order, *figure* left out.
WORDS = ["instrument", "score", "key", "measure", "stem", "note", "mode", "tie", "dynamic",
         "register", "beat", "scale", "interval", "resolution", "sharpen", "flat", "root",
         "part", "rest"]
FORMS = {w: [w, w + "s"] for w in WORDS}
FORMS["sharpen"] = ["sharpen", "sharpens", "sharpened", "sharpening", "sharpenings"]

# The qualifiers conventions.md lines 61 to 76 name, as the word directly before the token.
QUALIFIERS = {
    "score": {"candidate", "content", "total"},
    "key": {"map", "cache", "lookup"},
    "mode": {"operating"},
    "register": {"open-items", "decisions", "citation"},
}
# ... and as the word directly after it.
QUALIFIERS_AFTER = {"dynamic": {"programming"}}

JOIN = r"[-_/.]"


def blob_hash(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def code_spans(line: str):
    ticks = [i for i, c in enumerate(line) if c == "`"]
    return [(ticks[i], ticks[i + 1]) for i in range(0, len(ticks) - 1, 2)]


def classify(word: str, line: str, m: re.Match) -> str:
    s, e = m.start(), m.end()
    if any(a < s and e <= b for a, b in code_spans(line)):
        return "code"
    if re.search(r"[A-Za-z0-9_]" + JOIN + r"$", line[:s]) or re.match(JOIN + r"[A-Za-z0-9_]", line[e:]):
        return "joined"
    before = re.search(r"([A-Za-z-]+)\s+$", line[:s])
    if before and before.group(1).lower() in QUALIFIERS.get(word, ()):
        return "qualified"
    after = re.match(r"\s+([A-Za-z-]+)", line[e:])
    if after and after.group(1).lower() in QUALIFIERS_AFTER.get(word, ()):
        return "qualified"
    return "bare"


def pattern(word: str) -> re.Pattern:
    alts = "|".join(sorted(FORMS[word], key=len, reverse=True))
    return re.compile(r"(?<![A-Za-z0-9])(?:" + alts + r")(?![A-Za-z0-9])", re.I)


def main() -> int:
    folder = sys.argv[1]
    args = sys.argv[2:]
    appendix_b = int(args[args.index("--appendix-b-line") + 1]) if "--appendix-b-line" in args else None
    texts, blobs = {}, {}
    for f in SPECS:
        data = open(os.path.join(folder, f), "rb").read()
        blobs[f] = blob_hash(data)
        texts[f] = data.decode("utf-8").split("\n")

    if "--sample" in args or "--shares" in args:
        if appendix_b is None:
            sys.exit("--sample and --shares need --appendix-b-line")
        pools = {w: [] for w in WORDS}  # word -> [(file, line number, form, context)]
        for f in SPECS:
            lines = texts[f]
            for n, line in enumerate(lines, 1):
                if f == "FRAMEWORK.md" and n >= appendix_b:
                    continue
                for w in WORDS:
                    for m in pattern(w).finditer(line):
                        if classify(w, line, m) != "bare":
                            continue
                        prev = lines[n - 2] if n >= 2 else ""
                        nxt = lines[n] if n < len(lines) else ""
                        joined = prev + " " + line[:m.start()] + "[[" + m.group(0) + "]]" + line[m.end():] + " " + nxt
                        at = len(prev) + 1 + m.start()
                        ctx = joined[max(0, at - 150):at + 150 + 4].replace("\t", " ")
                        pools[w].append((f, n, m.group(0), ctx))

    if "--sample" in args:
        i = args.index("--sample")
        k, seed = int(args[i + 1]), int(args[i + 2])
        rng = random.Random(seed)
        print("id\tword\tfile\tline\tform\tsense\tkept")
        row = 0
        for w in WORDS:
            pool = pools[w]
            drawn = pool if len(pool) <= k else rng.sample(pool, k)
            for f, n, form, ctx in sorted(drawn, key=lambda t: (SPECS.index(t[0]), t[1])):
                row += 1
                print(f"{row}\t{w}\t{SHORT[f]}\t{n}\t{form}\t\t")
                print(f"{row}\t{w}\t{SHORT[f]}:{n}\t{ctx}", file=sys.stderr)
        return 0

    if "--shares" in args:
        sorted_rows = [l.rstrip("\n").split("\t") for l in open(args[args.index("--shares") + 1], encoding="utf-8")]
        head, body = sorted_rows[0], sorted_rows[1:]
        iw, isn, ik = head.index("word"), head.index("sense"), head.index("kept")
        z = 1.959964

        def wilson(x, n):
            p = x / n
            d = 1 + z * z / n
            c = (p + z * z / (2 * n)) / d
            h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
            return max(0.0, c - h), min(1.0, c + h)

        print("| Word | Bare uses | Sampled | M | V | N | of N, kept (F or Q) | Share N | 95% range of share N "
              "| Estimated N uses (range) |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        tot = [0, 0.0, 0.0, 0.0]
        for w in WORDS:
            rows_w = [r for r in body if r[iw] == w]
            senses = [r[isn] for r in rows_w]
            bad = [s for s in senses if s not in ("M", "V", "N")]
            bad += [r[ik] for r in rows_w if r[ik] not in ("", "F", "Q") or (r[ik] and r[isn] != "N")]
            if bad:
                sys.exit(f"unsorted or unknown sense or kept mark for {w}: {bad}")
            ck = sum(1 for r in rows_w if r[ik])
            n, total = len(senses), len(pools[w])
            cm, cv, cn = (senses.count(s) for s in ("M", "V", "N"))
            p = cn / n
            if n == total:
                lo = hi = p
                rng_txt = "exact (whole pool)"
            else:
                lo, hi = wilson(cn, n)
                rng_txt = f"{lo:.2f} to {hi:.2f}"
            est, elo, ehi = p * total, lo * total, hi * total
            tot = [tot[0] + total, tot[1] + est, tot[2] + elo, tot[3] + ehi]
            print(f"| *{w}* | {total} | {n} | {cm} | {cv} | {cn} | {ck} | {p:.2f} | {rng_txt} | "
                  f"{est:.0f} ({elo:.0f} to {ehi:.0f}) |")
        print(f"| **All nineteen** | **{tot[0]}** | | | | | | | | **{tot[1]:.0f}** "
              f"(sum of the range ends: {tot[2]:.0f} to {tot[3]:.0f}) |")
        return 0

    if "--detail" in args:
        i = args.index("--detail")
        word, f = args[i + 1], args[i + 2]
        for n, line in enumerate(texts[f], 1):
            for m in pattern(word).finditer(line):
                print(f"{n}\t{m.group(0)}\t{classify(word, line, m)}")
        return 0

    counts = {}  # (word, file, class, in_appendix_b) -> n
    for f in SPECS:
        for n, line in enumerate(texts[f], 1):
            app = f == "FRAMEWORK.md" and appendix_b is not None and n >= appendix_b
            for w in WORDS:
                for m in pattern(w).finditer(line):
                    k = (w, f, classify(w, line, m), app)
                    counts[k] = counts.get(k, 0) + 1

    def c(w, f, cls, app=None):
        return sum(v for (w2, f2, c2, a2), v in counts.items()
                   if w2 == w and f2 == f and c2 == cls and (app is None or a2 == app))

    print("Blobs counted:")
    for f in SPECS:
        print(f"- `{f}`: `{blobs[f][:10]}…`")
    print()
    print("Table 1. Bare uses per word and file, unsorted by sense.")
    print()
    head = ["Word", "FRAMEWORK (outside App. B)", "FRAMEWORK App. B", "L0/L1", "L2", "L3",
            "voice-leading axis", "measurement design", "Total (App. B left out)"]
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    col_tot = [0] * (len(head) - 1)
    for w in WORDS:
        row = [c(w, SPECS[0], "bare", False), c(w, SPECS[0], "bare", True)]
        row += [c(w, f, "bare") for f in SPECS[1:]]
        row.append(row[0] + sum(row[2:]))
        col_tot = [a + b for a, b in zip(col_tot, row)]
        print(f"| *{w}* | " + " | ".join(str(x) for x in row) + " |")
    print("| **All nineteen** | " + " | ".join(f"**{x}**" for x in col_tot) + " |")
    print()
    print("Table 2. The tokens not counted as bare, all six files together (Appendix B included).")
    print()
    print("| Word | Inside code | Joined | Qualified | Bare | All tokens |")
    print("|---|---|---|---|---|---|")
    for w in WORDS:
        r = [sum(c(w, f, cls) for f in SPECS) for cls in ("code", "joined", "qualified", "bare")]
        print(f"| *{w}* | " + " | ".join(str(x) for x in r) + f" | {sum(r)} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
