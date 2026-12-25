import os,json,hashlib,subprocess
R='C:/s/MS/'
def rd(p): return open(p,'rb').read().replace(b'\r\n',b'\n')
def cmpdir(a,b,skip=()):
    fa={f for f in os.listdir(a) if os.path.isfile(a+'/'+f)}-set(skip); fb={f for f in os.listdir(b) if os.path.isfile(b+'/'+f)}-set(skip)
    d=[f for f in fa&fb if rd(a+'/'+f)!=rd(b+'/'+f)]
    return len(fa),len(fb),sorted(fa^fb)[:5],len(d),sorted(d)[:8]
def man(p):
    j=json.load(open(p+'/corpus_manifest.json',encoding='utf-8'))
    for k in ('timestamp','git_hash','batch_analyze','joint_inference_dir'): j.pop(k,None)
    return j
print('start joint vs committed baroque',cmpdir('F/start/joint',R+'tools/corpus/baroque'))
for x in ('P0','P1','O1','Z1'):
    print(x,'joint',cmpdir('act4/%s/joint'%x,'F/start/joint'), man('act4/%s/joint'%x)==man('F/start/joint'))
    print(x,'legacy',cmpdir('act4/%s/legacy'%x,'F/start_legacy'), man('act4/%s/legacy'%x)==man('F/start_legacy'))
    print(x,'dump',cmpdir('act4/%s/dump'%x,'F/legacy_dump_base1'))
    print(x,'stderr',cmpdir('act4/%s/dump/_stderr'%x,'F/legacy_dump_base1/_stderr'))
    print(x,'a8',cmpdir('act4/%s/a8'%x,'G0/a8_start'))
print('base1 v 2',cmpdir('F/legacy_dump_base1','F/legacy_dump_base2'))
print('a8G1 v start',cmpdir('G/a8_G1','G0/a8_start'))
print('a8after v a8G1',cmpdir('G/a8_after','G/a8_G1'))
# snapshot vs previous commit
g=lambda *a: subprocess.run(['git','-C',R]+list(a),capture_output=True).stdout
P='f14f41c282313193cdb927e4b054cba0f26db347';H='79938d7c9ee5cf43f4f4312ce54e5c7e585db8a1'
def tree(c,p): return {l.split('\t')[1][len(p):]:l.split()[2] for l in g('ls-tree',c,p).decode().splitlines() if l.split()[1]=='blob'}
a=tree(P,'tools/robust_stop/'); s=tree(H,'tools/robust_stop/snapshot_2026-12-24_pre_run11_grader/'); h=tree(H,'tools/robust_stop/')
print('snapshot: prev files',len(a),'snap',len(s),'diff',[k for k in a if s.get(k)!=a[k]],'extra',set(s)-set(a))
print('changed at HEAD',[k for k in a if h.get(k)!=a[k]],set(h)^set(a))
for f in h:
    p='G/a8_G1/'+f
    if os.path.exists(p): print('ref vs a8_G1',f, g('show',H+':tools/robust_stop/'+f).replace(b'\r\n',b'\n')==rd(p))
m=json.loads(g('show',H+':tools/robust_stop/manifest.json')); sm=json.load(open('G/a8_G1/summary.json'))
print(json.dumps(m['presets']['baroque'],default=str)[:1500]); print(sm.keys()); 
b=sm.get('baroque') or sm['presets']['baroque']; print({k:(v if not isinstance(v,(dict,list)) else type(v).__name__) for k,v in b.items()})
