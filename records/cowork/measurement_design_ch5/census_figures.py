"""Census of the figures written in a score that the held corpora carry (measurement design, chapter 5, part 1;
2026-12-11).

Read-only. Three parts, one TSV block each on standard output, each block with its own header line.
1. Each DCML corpus folder under tools/dcml/: every chords/*.tsv. Counts, per corpus, the files; the files whose header
   carries a column whose name begins with "thoroughbass_level_"; the files with a value in at least one such column on
   at least one row; and the rows with such a value.
2. corpora/gt/Bach_chorale_FB (BCFB): every file in FB_source/musicXML_master ending in .musicxml or .xml; counts the
   files, the files holding at least one <figured-bass> element, and the elements.
3. Every other held folder that could carry figures in a score: each folder under corpora/ (one level below corpora/gt,
   corpora/expl and corpora/annot, the others whole) and tools/dcml/when_in_rome. Every file ending in .xml, .musicxml,
   .mxl, .mscx, .mscz, .krn or .mei is opened (the compressed .mxl and .mscz through zipfile) and searched for a figure
   encoding: "<figured-bass" (MusicXML), "<FiguredBass" (MuseScore), "<fb" followed by ">" or a space (MEI), and a
   Humdrum spine named "**fb", "**fba" or "**figb". Counts, per folder, the files of those kinds and the files holding
   at least one such encoding, with the first such file named. A file that cannot be opened is counted as unreadable.
Corpora with no chords folder, or with no such column or encoding, are listed with zeros so that their absence is
visible.

Usage: python -I census_figures.py <repository root> [--no-other | --only <folder> ...]
With --no-other, part 3 prints its header line and scans nothing. With --only, parts 1 and 2 are skipped and part 3
scans only the folders named (paths relative to the root, no header line). The device shell stops a command after 180
seconds, so the output of 2026-12-11 is the concatenation of a --no-other run and of --only runs over the part 3
folders in the order the full run takes them, corpora/ship/choco split at its subfolders.
"""
import csv
import os
import re
import sys
import zipfile

csv.field_size_limit(10**9)
EXT = (".xml", ".musicxml", ".mxl", ".mscx", ".mscz", ".krn", ".mei")
PAT = re.compile(rb"<figured-bass|<FiguredBass|<fb[\s>]|\*\*fb\b|\*\*fba\b|\*\*figb\b")


def dcml(folder):
    cdir = os.path.join(folder, "chords")
    if not os.path.isdir(cdir):
        return None
    files = with_col = with_fig = rows = 0
    for name in sorted(os.listdir(cdir)):
        if not name.endswith(".tsv"):
            continue
        files += 1
        with open(os.path.join(cdir, name), encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            cols = [c for c in (reader.fieldnames or []) if c.startswith("thoroughbass_level_")]
            if not cols:
                continue
            with_col += 1
            n = 0
            for row in reader:
                if any((row.get(c) or "").strip() for c in cols):
                    n += 1
            rows += n
            if n:
                with_fig += 1
    return files, with_col, with_fig, rows


def bcfb(folder):
    mdir = os.path.join(folder, "FB_source", "musicXML_master")
    files = with_fig = elems = 0
    for name in sorted(os.listdir(mdir)):
        if not (name.endswith(".musicxml") or name.endswith(".xml")):
            continue
        files += 1
        with open(os.path.join(mdir, name), encoding="utf-8", errors="replace") as fh:
            n = fh.read().count("<figured-bass")
        elems += n
        if n:
            with_fig += 1
    return files, with_fig, elems


def has_figures(path):
    if path.endswith((".mxl", ".mscz")):
        with zipfile.ZipFile(path) as z:
            for info in z.infolist():
                if info.filename.endswith((".xml", ".musicxml", ".mscx")) and "META-INF" not in info.filename:
                    if PAT.search(z.read(info)):
                        return True
        return False
    with open(path, "rb") as fh:
        return bool(PAT.search(fh.read()))


def scan(folder):
    files = hits = bad = 0
    first = ""
    for dp, dns, fns in os.walk(folder):
        dns[:] = [d for d in dns if d != ".git"]
        for fn in sorted(fns):
            if not fn.lower().endswith(EXT):
                continue
            files += 1
            p = os.path.join(dp, fn)
            try:
                if has_figures(p):
                    hits += 1
                    if not first:
                        first = os.path.relpath(p, folder)
            except Exception:
                bad += 1
    return files, hits, bad, first


def main():
    root = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--only":
        for rel in sys.argv[3:]:
            r = scan(os.path.join(root, rel))
            print("\t".join([rel] + [str(x) for x in r]))
            sys.stdout.flush()
        return
    print("\t".join(["dcml_corpus", "chords_files", "files_with_thoroughbass_columns", "files_with_a_figure",
                     "figured_rows"]))
    base = os.path.join(root, "tools", "dcml")
    for n in sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))):
        r = dcml(os.path.join(base, n))
        if r is None:
            print("\t".join([f"dcml/{n}", "no chords folder", "0", "0", "0"]))
        else:
            print("\t".join([f"dcml/{n}"] + [str(x) for x in r]))
        sys.stdout.flush()
    print()
    print("\t".join(["bcfb_folder", "files", "files_with_a_figured_bass_element", "figured_bass_elements"]))
    r = bcfb(os.path.join(root, "corpora", "gt", "Bach_chorale_FB"))
    print("\t".join(["BCFB/musicXML_master"] + [str(x) for x in r]))
    print()
    print("\t".join(["other_folder", "score_files", "files_with_a_figure_encoding", "unreadable", "first_such_file"]))
    folders = []
    cdir = os.path.join(root, "corpora")
    for top in sorted(os.listdir(cdir)):
        tp = os.path.join(cdir, top)
        if not os.path.isdir(tp):
            continue
        if top in ("gt", "expl", "annot"):
            folders += [os.path.join("corpora", top, d) for d in sorted(os.listdir(tp))
                        if os.path.isdir(os.path.join(tp, d))]
        else:
            folders.append(os.path.join("corpora", top))
    folders.append(os.path.join("tools", "dcml", "when_in_rome"))
    if len(sys.argv) > 2 and sys.argv[2] == "--no-other":
        return
    for rel in folders:
        r = scan(os.path.join(root, rel))
        print("\t".join([rel.replace(os.sep, "/")] + [str(x) for x in r]))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
