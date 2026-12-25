import json,os
W='C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/V2/'
L=lambda p:{x['lo']:x for x in (json.loads(l) for l in open(p,encoding='utf-8') if l.endswith('\n')) if x['type']=='selection'}
f=lambda r:[(x['start'],x['end'],x['key'],x['romanNumeral']) for x in r]
for n in('op43n05','op65n06','BWV809'):
    D={}
    for e in('HEAD','U1'):
        if not os.path.exists(f'{W}un_{n}_{e}_g.jsonl'): continue
        P=L(f'{W}un_{n}_{e}_p.jsonl');G=L(f'{W}un_{n}_{e}_g.jsonl')
        if e=='HEAD': P0=P
        tot=0;ds=[]
        for lo,p in P.items():
            if lo not in G or 'steps' not in G[lo]: continue
            for s,t in zip(p['steps'],G[lo]['steps']):
                tot+=1
                if s['reading']!=t['reading']: ds.append((lo,s['k'],s['spanStartTick'],s['spanEndTick'],f(s['reading']),f(t['reading'])))
        D[e]={d[:2] for d in ds}
        print(n,e,'compared',tot,'differ',len(ds))
        for d in ds: print('  ',d[:4],'\n     product',str(d[4])[:500],'\n     whole  ',str(d[5])[:500])
        if e=='U1': print('  product HEAD vs U1 answers differing at bars',[b for b in P if P[b].get('answer')!=P0[b].get('answer')])
