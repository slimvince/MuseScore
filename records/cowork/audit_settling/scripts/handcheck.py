import csv, random, subprocess, importlib.util, os, sys
R='/home/user/slimvince/musescore'
spec=importlib.util.spec_from_file_location('gi',R+'/tools/audit/gen_inventory.py'); gi=importlib.util.module_from_spec(spec); spec.loader.exec_module(gi)
rows=list(csv.DictReader(open(sys.argv[1])))
ex=[r for r in rows if r['settled']=='exempt' and r['in_module']=='yes' and r['kind']=='function']
random.seed(int(sys.argv[2])); smp=random.sample(ex, int(sys.argv[3]))
status={(r['file'],r['name']):r['settled'] for r in rows}
segs=[('tools/batch_analyze.cpp',5380,5602)]+[(l.split('\t')[0],int(l.split('\t')[1]),int(l.split('\t')[2])) for l in open(sys.argv[4]).read().splitlines()[1:]]
cache={}
def encl(path,ln):
    if path not in cache:
        t=subprocess.run(['git','-C',R,'show','HEAD:'+path],capture_output=True,text=True).stdout.replace('\r','')
        cache[path]=gi.extract_functions(gi.blank_code(t))
    best=None
    for f in cache[path]:
        if f['start_line']<=ln<=f['end_line'] and (best is None or f['end_line']-f['start_line']<best['end_line']-best['start_line']): best=f
    return best['name'] if best else '<file-scope>'
for r in sorted(smp,key=lambda r:r['file']):
    out=subprocess.run(['git','-C',R,'grep','-n','-w',r['name'],'HEAD','--','src','tools/batch_analyze.cpp',':!*/tests/*'],capture_output=True,text=True).stdout.splitlines()
    print('##',r['name'],r['file'].split('composing/')[1],r['start'])
    for o in out:
        _,p,ln,txt=o.split(':',3)
        t=txt.strip()
        if t.startswith('//') or t.startswith('*') or t.startswith('///'): continue
        e=encl(p,int(ln))
        seg=any(f==p and a<=int(ln)<=z for f,a,z in segs)
        st=status.get((p,e),'not-RL')
        print('   %s:%s in %s [%s%s] %s'%(p.split('/')[-1],ln,e,st,' SEG' if seg else '',t[:70]))
