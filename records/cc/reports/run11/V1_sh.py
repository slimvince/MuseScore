"""show scratch files: sh.py path[:n] ... (n first lines, -n last lines), dirs are listed"""
import sys,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=int(os.environ.get('W','400'))
for a in sys.argv[1:]:
    p,_,n=a.partition(':'); q=os.path.join(S,p); print('==',a)
    if os.path.isdir(q):
        L=sorted(os.listdir(q)); print(len(L),' '.join(L)[:int(n or 2500)]); continue
    if not os.path.exists(q): print('ABSENT'); continue
    L=open(q,encoding='utf-8',errors='replace').read().splitlines()
    n=int(n or 40); L=L[:n] if n>0 else L[n:]
    for l in L: print(l[:W])
