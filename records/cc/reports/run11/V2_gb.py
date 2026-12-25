import re,collections,json
t=open('act4/guard_before/cpp.txt',encoding='utf-8',errors='replace').read()
print(len(t)); print('\n'.join(l for l in t.splitlines() if re.match(r'\[ +(FAILED|OK|PASSED) +\]',l) or 'tests ran' in l))
print(collections.Counter(re.findall(r"place '([^']*)' (touched|read or made)",t)))
print(open('act4/guard_before/python.txt',encoding='utf-8').read()[:3000])
print('O before'); print(open('act4/O1/before.txt',encoding='utf-8').read()[:5000])
for x in ('P0','P1','O1','Z1','G1'):
    s=json.load(open('act4/%s/suite/summary.json'%x)); print(x, open('act4/%s/suite/summary.md'%x,encoding='utf-8').read()[:4600] if x in('Z1',) else list(s)[:10])
