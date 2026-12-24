"""usage: key_establish.py <tools dir> <repo root holding tools/dcml> <out json> <out md table>

Every distinct (globalkey, localkey) pair of the ten DCML corpora: the tonic and mode dcml_joint_grade reads
(annotation_local_key, then compare_rn._dcml_key_tonic, as the grader's verdicts read it) against music21's
roman.RomanNumeral(localkey, globalkey), at its default setting and at Minor67Default.FLAT."""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, sys.argv[1])
import compare_rn as crn
import dcml_joint_grade as djg
import music21
from music21 import key as m21key, roman

FLAT = roman.Minor67Default.FLAT
NAT = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def m21_key(s):
    return m21key.Key(s[0] + s[1:].replace('b', '-'))


def m21_name(s):
    """DCML's 'b' accidental is '-'-or-'b' prefix in music21 figures; a leading 'b' is read as a flat."""
    return s


def read(chain, gk, setting):
    """The chain as one music21 figure (music21 reads 'vi/V' as vi of V); (tonic pc, is major, spelled, quality)."""
    kw = {} if setting is None else {'sixthMinor': setting, 'seventhMinor': setting}
    r = roman.RomanNumeral(m21_name(chain), m21_key(gk), **kw)
    return r.root().pitchClass, r.quality, r.root().name


def read_links(chain, gk, setting):
    """The chain link by link from the right, each link a RomanNumeral in the key the link before names."""
    kw = {} if setting is None else {'sixthMinor': setting, 'seventhMinor': setting}
    k = m21_key(gk)
    for link in reversed(chain.split('/')):
        r = roman.RomanNumeral(m21_name(link), k, **kw)
        k = m21key.Key(r.root().name, 'major' if r.quality == 'major' else 'minor')
        q = r.quality
    return k.tonic.pitchClass, q, k.tonic.name


def rows():
    root = Path(sys.argv[2])
    for label, cfg in crn.CROSS_CORPORA.items():
        for f in sorted((root / cfg['tsv_dir']).glob('*.tsv')):
            with open(f, newline='', encoding='utf-8') as h:
                for r in csv.DictReader(h, delimiter='\t'):
                    yield label, f.name, r


pairs, corp, flags = Counter(), {}, {}
form = Counter()
for label, name, r in rows():
    p = (r.get('globalkey') or '', r.get('localkey') or '')
    pairs[p] += 1
    corp.setdefault(p, set()).add(label)
    flags.setdefault(p, set()).add((r.get('globalkey_is_minor'), r.get('localkey_is_minor')))

out = []
for (gk, lk), n in sorted(pairs.items()):
    local = djg.annotation_local_key(SimpleNamespace(local_key=lk, global_key=gk))
    ours = crn._dcml_key_tonic(local)
    e = {'global': gk, 'local': lk, 'rows': n, 'corpora': sorted(corp[(gk, lk)]), 'grader_key': local,
         'grader': list(ours), 'ms3_flags': sorted(map(list, flags[(gk, lk)]))}
    if not gk or not lk:
        e['error'] = 'empty cell'
        out.append(e)
        continue
    for nm, st in (('default', None), ('flat', FLAT)):
        for how, fn in (('figure', read), ('links', read_links)):
            try:
                pc, q, sp = fn(lk, gk, st)
                e[f'{nm}_{how}'] = [pc, {'major': True, 'minor': False}.get(q), sp, q]
            except Exception as ex:
                e[f'{nm}_{how}'] = f'{type(ex).__name__}: {ex}'
    # a lower-case vi or vii link read in a minor key (the convention's case)
    ctx_minor = gk[0].islower()
    e['lower67_in_minor'] = False
    for link in reversed(lk.split('/')):
        base = link.lstrip('#b')
        if ctx_minor and base in ('vi', 'vii'):
            e['lower67_in_minor'] = True
        ctx_minor = base.islower()
    out.append(e)

Path(sys.argv[3]).write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


def same(e, k):
    return isinstance(e.get(k), list) and e[k][:2] == e['grader']


L = [f'music21 {music21.__version__}; {len(out)} pairs, {sum(pairs.values())} rows', '']
for k in ('default_figure', 'default_links', 'flat_figure', 'flat_links'):
    d = [e for e in out if not same(e, k)]
    L.append(f'- `{k}`: {len(out) - len(d)} of {len(out)} equal; {len(d)} differ, {sum(e["rows"] for e in d)} rows; of '
             f'these {sum(1 for e in d if e.get("lower67_in_minor"))} read a lower-case vi or vii in a minor key')
nk = [e for e in out if e.get('lower67_in_minor')]
L.append(f'- pairs with a lower-case vi or vii read in a minor key: {len(nk)}, {sum(e["rows"] for e in nk)} rows')
L.append(f'- chained local keys: {sum(1 for e in out if "/" in e["local"])} pairs')
bad = [e for e in out for fl in e['ms3_flags']
       if fl[0] not in ('', None) and (fl[0] == '1') != e['global'][:1].islower()
       or fl[1] not in ('', None) and e['grader'][1] is not None and (fl[1] == '1') == e['grader'][1]]
L.append(f"- mode against the tables' own `globalkey_is_minor` / `localkey_is_minor`: {len(bad)} pairs differ")
L.append(f'- grader reads no key (dcml_keyfail): {sum(1 for e in out if e["grader"][0] is None)} pairs')
L += ['', '| global | local | rows | grader (key, tonic, major) | music21 default | default, by links | FLAT | FLAT, by '
      'links |', '|---|---|---|---|---|---|---|---|']
for e in out:
    if not all(same(e, k) for k in ('default_figure', 'default_links', 'flat_figure', 'flat_links')):
        L.append(f"| {e['global']} | {e['local']} | {e['rows']} | {e['grader_key']} {e['grader']} | "
                 f"{e.get('default_figure')} | {e.get('default_links')} | {e.get('flat_figure')} | "
                 f"{e.get('flat_links')} |")
Path(sys.argv[4]).write_text('\n'.join(L) + '\n', encoding='utf-8')
print('\n'.join(L[:12]))
