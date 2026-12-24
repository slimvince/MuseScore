"""run 9's script on run 9's data, with the worktree's graders, against S_tables.json: every figure, exactly."""
import json,sys
a,b=(json.load(open(p,encoding='utf-8')) for p in sys.argv[1:3]); d=[]; n=0
def w(x,y,p):
    global n
    if isinstance(x,dict) and isinstance(y,dict):
        for k in sorted(set(x)|set(y)): w(x.get(k),y.get(k),p+'/'+k)
    else:
        n+=1
        if x!=y: d.append(f'{p}: {x} / {y}')
w(a,b,''); t=f"{n} figures compared, {len(d)} differ\n"+'\n'.join(d)+f"\nselections: i {b['i']['selections (first step)']}, ii {b['ii']['selections (first step)']}, iii {b['iii']['selections (first step)']}\nOVERALL: {'PASS' if not d else 'FAIL'}\n"
open(sys.argv[3],'w',encoding='utf-8').write(t); print(t)
