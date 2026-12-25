"""Nothing lost: every row and every detail file of the base is still there word for word."""
import subprocess,sys,re,os
R=sys.argv[1]; base=sys.argv[2]
show=lambda f: subprocess.run(['git','show',f'{base}:{f}'],cwd=R,capture_output=True).stdout.decode()
now=lambda f: open(os.path.join(R,f),encoding='utf-8').read()
bare=lambda l: re.sub(r'^(\| OI-\d+ \| )\[[A-Z][^\]]*\] ',r'\1',l)
old=[l for l in show('OPEN_ITEMS.md').splitlines() if l.startswith('| OI-')]
idx={bare(l) for l in now('OPEN_ITEMS.md').splitlines()}; arc=set(now('OPEN_ITEMS_ARCHIVE.md').splitlines())
ids={l.split(' | ')[0].strip('| ') for l in now('OPEN_ITEMS.md').splitlines() if l.startswith('| OI-')}
lost=[l[:12] for l in old if bare(l) not in idx and bare(l) not in arc]
stub=[x for x in lost if 'ARCHIVED 20' in next(l for l in old if l.startswith(x))]
print('rows',len(old),'neither kept nor archived word for word:',[x for x in lost if x not in stub],'| earlier short rows that only gained a pointer:',len(stub))
print('numbers missing:',[l[:12] for l in old if l.split(' | ')[0].strip('| ') not in ids])
fs=[f for f in subprocess.run(['git','ls-tree','-r','--name-only',base,'open_items/'],cwd=R,capture_output=True,text=True).stdout.split() if re.search(r'OI-\d+\.md$',f)]
print('detail files',len(fs),'changed other than by adding at the end:',[f for f in fs if not now(f).startswith(show(f).rstrip('\n'))])
print('archive only added to:',now('OPEN_ITEMS_ARCHIVE.md').startswith(show('OPEN_ITEMS_ARCHIVE.md').rstrip('\n')))
other=[l for l in show('OPEN_ITEMS.md').splitlines() if not l.startswith('| OI-') and l.strip()]; s=now('OPEN_ITEMS.md').splitlines()
print('other index lines missing:',[l[:60] for l in other if l not in s])
