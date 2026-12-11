"""Count the places of RomanText's `||` in the tracked analysis*.txt files of the When in Rome clone.
Run inside tools/dcml/when_in_rome: python3 <this file>. Written 2026-12-11 for chapter 4's §C4.3 (Cowork)."""
import re, subprocess, collections
files = [f for f in subprocess.run(['git', 'ls-files'], capture_output=True, text=True).stdout.split('\n')
         if re.search(r'/analysis[^/]*\.txt$', f)]
print('files', len(files))
beat = re.compile(r'^b\d'); key = re.compile(r'^[A-Ga-g][#b-]*:$'); rep = re.compile(r'^:?\|\|:?$|^:\|\|$')
cnt = collections.Counter(); ex = collections.defaultdict(list)
for f in files:
    for ln in open(f, encoding='utf-8', errors='replace'):
        t = ln.split()
        if not t or not re.match(r'^m\d', t[0]):
            continue
        for i, tok in enumerate(t):
            if tok != '||':
                continue
            nxt = t[i + 1] if i + 1 < len(t) else None
            prv = t[i - 1]
            first = (i == 1)
            prv_num = not first and not beat.match(prv) and not key.match(prv)
            if nxt is None: k = 'end of line'
            elif beat.match(nxt): k = 'before a beat token' + (' (opening the line)' if first else '')
            elif nxt in (':||', '||:', ':||:'): k = 'before a repeat sign'
            elif first: k = 'opening the line, before a key token or numeral'
            elif not prv_num: k = 'after a beat or key token, not before a beat token'
            elif key.match(nxt): k = 'between two numerals, key token after'
            else: k = 'between two numerals, no key token after'
            cnt[k] += 1
            if len(ex[k]) < 4: ex[k].append(f.split('/Corpus/')[-1][:70] + ' :: ' + ln.strip()[:60])
for k, v in sorted(cnt.items(), key=lambda x: -x[1]):
    print(f'{v:6d}  {k}')
    for x in ex[k]: print('          ', x)
