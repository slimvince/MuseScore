"""Census of the phrase, cadence and section marks the held annotations write (measurement design, chapter 5, its
second portion; 2026-12-11).

Read-only. Two parts, chosen on the command line.

DCML part (the default): for each corpus folder under tools/dcml/ given on the command line (all when none is given),
reads every harmonies/*.tsv and counts, over the rows with a label: the files, and the files with at least one cadence
label; the cadence labels (`cadence` column), those written without a chord (the label starts with `|`), and those on
a row whose `phraseend` holds `}` (a `}` or a `}{`); for each other cadence label, the nearest row in the same file
whose `phraseend` holds `}`, by the `quarterbeats` column: earlier, later, or none in the file, with the median and the
largest distance in quarter notes; the rows whose `phraseend` holds `}` and their share carrying a cadence label; the
rows whose `phraseend` holds `{` (a `{` or a `}{`), `}{`, and the backslash mark. A row whose `quarterbeats` is empty
is counted apart (`no_qb`) and not placed. `quarterbeats` may be written as a fraction (`35/3`).

When in Rome part (`--wir`): over the analysis files of the nested clone tools/dcml/when_in_rome (tracked `.txt` files
whose name contains `analysis`, the list read with `git ls-files -z`, as census_elaborations.py does), per top folder
under `Corpus/`: the files; the files with a `||` in a measure line (a line starting with `m` and a digit) and the
`||` tokens by the token after them: none (the end of the line), a beat token (`b` and a digit), a key token (a note
name, optional accidentals, then `:`), or other; the files with a `Form:` line and the `Form:` lines; the files with a
`Note:` line holding the word `cadence` (any case). Last, the pieces under `Corpus/Variations_and_Grounds` with both an
`analysis.txt` and an `analysis_B.txt`, and how many of those pairs write `||` in both files.

Usage: python -I census_phrases_cadences.py <repository root> [corpus ...]
       python -I census_phrases_cadences.py <repository root> --wir
"""
import csv
import os
import re
import statistics
import subprocess
import sys
from collections import Counter
from fractions import Fraction


def qb(value):
    v = (value or "").strip()
    if not v:
        return None
    return Fraction(v)


def dcml(folder):
    hdir = os.path.join(folder, "harmonies")
    if not os.path.isdir(hdir):
        return None
    c = Counter()
    dists = []
    for name in sorted(os.listdir(hdir)):
        if not name.endswith(".tsv"):
            continue
        c["files"] += 1
        with open(os.path.join(hdir, name), encoding="utf-8", newline="") as fh:
            rows = [r for r in csv.DictReader(fh, delimiter="\t") if (r.get("label") or "").strip()]
        ends = [qb(r.get("quarterbeats")) for r in rows if "}" in (r.get("phraseend") or "")]
        ends = [e for e in ends if e is not None]
        has_cad = False
        for r in rows:
            pe = (r.get("phraseend") or "").strip()
            cad = (r.get("cadence") or "").strip()
            if "}" in pe:
                c["rows_close"] += 1
                if cad:
                    c["rows_close_with_cadence"] += 1
            if "{" in pe:
                c["rows_open"] += 1
            if "}{" in pe:
                c["rows_interlock"] += 1
            if "\\" in pe:
                c["rows_backslash"] += 1
            if not cad:
                continue
            has_cad = True
            c["cadences"] += 1
            if r["label"].strip().startswith("|"):
                c["cad_no_chord"] += 1
            if "}" in pe:
                c["cad_on_close_row"] += 1
                continue
            t = qb(r.get("quarterbeats"))
            if t is None:
                c["cad_no_qb"] += 1
                continue
            if not ends:
                c["cad_no_close_in_file"] += 1
                continue
            near = min(ends, key=lambda e: (abs(e - t), e))
            if near < t:
                c["cad_close_earlier"] += 1
            elif near > t:
                c["cad_close_later"] += 1
            else:
                c["cad_close_same_time"] += 1
            dists.append(abs(near - t))
        c["files_with_cadence"] += has_cad
    med = str(float(statistics.median(dists))) if dists else "-"
    mx = str(float(max(dists))) if dists else "-"
    return c, med, mx


DCML_COLS = ["files", "files_with_cadence", "cadences", "cad_no_chord", "cad_on_close_row", "cad_close_same_time",
             "cad_close_earlier", "cad_close_later", "cad_no_close_in_file", "cad_no_qb", "rows_close",
             "rows_close_with_cadence", "rows_open", "rows_interlock", "rows_backslash"]

BEAT = re.compile(r"^b\d")
KEY = re.compile(r"^[A-Ga-g][#b-]*:$")
MEASURE = re.compile(r"^m\d")


def wir(root):
    clone = os.path.join(root, "tools", "dcml", "when_in_rome")
    out = subprocess.run(["git", "-C", clone, "ls-files", "-z"], capture_output=True, check=True).stdout
    paths = [p for p in out.decode("utf-8").split("\0") if p.endswith(".txt") and "analysis" in os.path.basename(p)]
    per = {}
    pipes_by_file = {}
    for p in paths:
        parts = p.split("/")
        top = parts[1] if parts[0] == "Corpus" and len(parts) > 2 else parts[0]
        c = per.setdefault(top, Counter())
        c["files"] += 1
        has_pipe = has_form = has_note = False
        with open(os.path.join(clone, p), encoding="utf-8", errors="replace") as fh:
            for line in fh:
                s = line.strip()
                if s.startswith("Form:"):
                    c["form_lines"] += 1
                    has_form = True
                elif s.startswith("Note:"):
                    if re.search(r"cadence", s, re.IGNORECASE):
                        has_note = True
                elif MEASURE.match(s):
                    toks = s.split()
                    for i, tok in enumerate(toks):
                        if tok != "||":
                            continue
                        has_pipe = True
                        c["pipe_tokens"] += 1
                        nxt = toks[i + 1] if i + 1 < len(toks) else None
                        if nxt is None:
                            c["pipe_end_of_line"] += 1
                        elif BEAT.match(nxt):
                            c["pipe_before_beat"] += 1
                        elif KEY.match(nxt):
                            c["pipe_before_key"] += 1
                        else:
                            c["pipe_other"] += 1
        c["files_with_pipe"] += has_pipe
        c["files_with_form"] += has_form
        c["files_note_cadence"] += has_note
        pipes_by_file[p] = has_pipe
    pairs = both = 0
    for p in paths:
        if p.startswith("Corpus/Variations_and_Grounds/") and os.path.basename(p) == "analysis_B.txt":
            a = os.path.join(os.path.dirname(p), "analysis.txt")
            if a in pipes_by_file:
                pairs += 1
                both += pipes_by_file[a] and pipes_by_file[p]
    return per, pairs, both


WIR_COLS = ["files", "files_with_pipe", "pipe_tokens", "pipe_end_of_line", "pipe_before_beat", "pipe_before_key",
            "pipe_other", "files_with_form", "form_lines", "files_note_cadence"]


def main():
    root = sys.argv[1]
    if sys.argv[2:3] == ["--wir"]:
        print("\t".join(["when_in_rome_folder"] + WIR_COLS))
        per, pairs, both = wir(root)
        total = Counter()
        for top in sorted(per):
            total.update(per[top])
            print("\t".join([top] + [str(per[top][k]) for k in WIR_COLS]))
        print("\t".join(["(all)"] + [str(total[k]) for k in WIR_COLS]))
        print(f"variations_pairs_analysis_and_analysis_B\t{pairs}\tboth_write_pipe\t{both}")
        return
    base = os.path.join(root, "tools", "dcml")
    names = sys.argv[2:] or sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    print("\t".join(["corpus"] + DCML_COLS + ["median_distance_qb", "largest_distance_qb"]))
    for n in names:
        r = dcml(os.path.join(base, n))
        if r is None:
            print("\t".join([n, "no harmonies folder"]))
            continue
        c, med, mx = r
        print("\t".join([n] + [str(c[k]) for k in DCML_COLS] + [med, mx]))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
