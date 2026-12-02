#!/usr/bin/env python3
"""Reading aid for the axis reading pass: does the mechanical part of reading a paper in the container,
so a Cowork sitting reads only the pages it needs.

Not a measurement tool: nothing it prints is ever quoted or relied on in an extract. Quotations and
figures are always checked in the paper's own text (`pages` output), never in the map.

  python3 -I paper_digest.py map OUTDIR PAPER.pdf [PAPER.pdf ...]
      For each paper: page count (pdfinfo), word count, the first lines of page 1 (identity),
      a heading map with page numbers, and table/figure captions with page numbers.
      Writes OUTDIR/<name>.txt (reading order, page markers) and OUTDIR/<name>.layout.txt
      (layout order, page markers, for tables). Prints the maps only.

  python3 -I paper_digest.py pages OUTDIR/<name>.txt FIRST-LAST [--layout]
      Prints those pages, blank lines removed, each page headed by its number.
      --layout reads <name>.layout.txt instead (tables keep their columns). Nothing else is dropped.
"""
import os, re, subprocess, sys

HEAD = re.compile('|'.join([
    r'^(\d+(\.\d+)*\.?|[IVX]+\.|Appendix [A-Z])\s+[A-Z][^.]{2,80}$',          # "3.2 Defining skip-grams"
    r'^(Abstract|Introduction|Background|Methods?|Results|Discussion|Conclusions?|References'
    r'|Evaluation|Experiments?|Corpora|ABSTRACT|INTRODUCTION|CONCLUSION|REFERENCES)\s*$',
    r'^\[\d+\.1\]',                                                           # MTO paragraph [n.1]
]))
CAP = re.compile(r'^\s*(Table|Figure|Fig\.|Example)\s+\d+[.:]')


def run(args):
    return subprocess.run(args, capture_output=True, text=True, check=True).stdout


def split_pages(path):
    return open(path, encoding='utf-8', errors='replace').read().split('\f')


def write_marked(pages, out):
    with open(out, 'w', encoding='utf-8') as f:
        for i, p in enumerate(pages, 1):
            if i == len(pages) and not p.strip():
                break
            f.write(f'=== p {i} ===\n{p}\n')


def cmd_map(outdir, pdfs):
    os.makedirs(outdir, exist_ok=True)
    for pdf in pdfs:
        name = os.path.splitext(os.path.basename(pdf))[0]
        info = run(['pdfinfo', pdf])
        npages = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
        raw, lay = os.path.join(outdir, name + '.raw.tmp'), os.path.join(outdir, name + '.lay.tmp')
        run(['pdftotext', pdf, raw]); run(['pdftotext', '-layout', pdf, lay])
        pages = split_pages(raw)
        write_marked(pages, os.path.join(outdir, name + '.txt'))
        write_marked(split_pages(lay), os.path.join(outdir, name + '.layout.txt'))
        os.remove(raw); os.remove(lay)
        words = sum(len(p.split()) for p in pages)
        print(f'##### {name}\npages (pdfinfo): {npages}; words: {words}; '
              f'words per page: ' + ' '.join(str(len(p.split())) for p in pages[:npages]))
        first = [l.strip() for l in pages[0].splitlines() if l.strip()][:12]
        print('page 1 begins: ' + ' | '.join(first))
        print('headings and captions (page: text) — a heading absent here is NOT proof the section is absent:')
        for i, p in enumerate(pages, 1):
            lines = [l.strip() for l in p.splitlines() if l.strip()]
            for j, s in enumerate(lines):
                if re.match(r'^\d+(\.\d+)*\.$', s) and j + 1 < len(lines) and len(lines[j + 1]) < 80 \
                        and lines[j + 1][:1].isupper():                       # number alone, title next line
                    print(f'  {i}: {s} {lines[j + 1][:80]}')
                elif len(s) < 90 and (HEAD.match(s) or CAP.match(s)):
                    print(f'  {i}: {s[:88]}')
        print()


def cmd_pages(path, rng, layout):
    if layout:
        path = path[:-4] + '.layout.txt' if path.endswith('.txt') and not path.endswith('.layout.txt') else path
    a, b = (int(x) for x in rng.split('-')) if '-' in rng else (int(rng), int(rng))
    cur = 0
    for l in open(path, encoding='utf-8'):
        m = re.match(r'^=== p (\d+) ===$', l.rstrip('\n'))
        if m:
            cur = int(m.group(1))
            if a <= cur <= b:
                print(l, end='')
            continue
        if a <= cur <= b and l.strip():
            print(l.rstrip())


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'map':
        cmd_map(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) >= 4 and sys.argv[1] == 'pages':
        cmd_pages(sys.argv[2], sys.argv[3], '--layout' in sys.argv[4:])
    else:
        print(__doc__); sys.exit(2)
