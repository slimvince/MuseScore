import pickle,json,glob,os,collections
facts={p:pickle.load(open(f'M/facts/{p}.pkl','rb')) for p in ('i','ii','iii')}
n=0;hits=[];cand=0
for r in ('r1','r2','r3','r4','r5','ext/r1','ext/r2','ext/r3','ext/r4'):
    for pop in facts:
        for f in glob.glob(f'M/runs/{r}/{pop}/*.jsonl'):
            pid=os.path.basename(f)[:-6]; F=facts[pop].get(pid)
            if not F or 'measures' not in F: continue
            rows=F['measures']['rows']
            if len(rows)<2: continue
            b2=rows[1][3]; e1=rows[0][4]
            n+=1
            seen=collections.defaultdict(list)
            for l in open(f,encoding='utf-8'):
                x=json.loads(l)
                if x['type']!='selection' or 'steps' not in x: continue
                a=x['selStartTick']
                for s in x['steps']:
                    snd='fromTick' in s
                    fr=s['fromTick'] if snd else (a if s['k']==0 else s['spanStartTick'])
                    key=(s['spanStartTick'],s['spanEndTick'],s['reachesStart'],s['reachesEnd'])
                    seen[key].append((fr,x['index'],x['step'],x.get('stepUnit','bars'),s['k'],a))
            for k,v in seen.items():
                inside=[y for y in v if y[0]<b2 and k[0]>=b2 and not k[2]]
                outside=[y for y in v if y[0]>=b2]
                if inside: cand+=1
                if inside and outside: hits.append((r,pop,pid,k,b2,v))
print('runs',n,'spans starting in a silence of bar 1 with first event later',cand,'collisions',len(hits))
for h in hits[:30]: print(h)
