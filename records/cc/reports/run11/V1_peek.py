import pickle,os,json,collections
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in ('i','ii','iii'):
    d=pickle.load(open(f'{S}/M/data/{p}.pkl','rb')); print(p,type(d),len(d)); c=d[0]
    print({k:(v if len(str(v))<200 else str(v)[:200]) for k,v in c.items()})
    print(collections.Counter(x['round'] for x in d))
j=json.load(open(f'{S}/M/M_clicks.json')); print(j['rule'][:200]); 
for p in j['clicks']:
    cl=[(k,x) for k,v in j['clicks'][p].items() for x in v]
    print(p,len(cl),'bar0',sum(x['measure']==0 for _,x in cl),'bar0 used',sum(x['measure']==0 for _,x in cl if x['index']<8), 'none',sum(x['measure'] is None for _,x in cl))
n=len(os.listdir(f'{S}/Z/neutral7')); print(n,[f for f in os.listdir(f'{S}/Z/neutral7') if 'joint' in f or 'legacy' in f].__len__(),[f for f in os.listdir(f'{S}/Z/neutral') if 'joint' in f or 'legacy' in f].__len__())
