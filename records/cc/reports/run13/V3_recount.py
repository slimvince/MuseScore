# V3: independent recount from raw .tsv; own text parser and own label lookup (only the label LOADERS of tools/ are used)
import json,re,sys
from collections import Counter,defaultdict
sys.path.insert(0,"C:/s/MS/tools")
import dcml_parser as D
S="C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad"
P=json.load(open("C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/setup/populations.json",encoding="utf-8"))
P={k:{x["id"]:x for x in v} for k,v in P.items()}
I=json.load(open(S+"/P/clicks/ids.json",encoding="utf-8"))
L=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def pc(s): return (L[s[0].upper()]+s.count("#")-s[1:].count("b"))%12
def rd(f):
    o=[]
    for l in open(f,encoding="utf-8",errors="replace"):
        x=l.rstrip("\r\n").split("\t")
        if x[0]=="CLICK": o.append((int(x[1]),int(x[2]),x[3] if len(x)>3 else ""))
    return o
def shown(t):
    head,_,tail=t.partition("key: ")
    ch=None
    if head.startswith("Chord: "):
        ch=head[7:].split(" | ")[0].split(" in key")[0]; ch=re.sub(r" \(-?[\d.]+\)\s*$","",ch).strip()
    key=tail.strip() or None
    r=pc(re.match(r"[A-G](?:##|bb|#|b)?",ch)[0]) if ch else None
    k=(pc(key.split()[0]),key.split()[1]) if key else None
    return ch,r,key,k
def lkey(k):   # label key string: upper=major, lower=minor
    k=k.strip(); m=re.match(r"([A-Ga-g])([#b]*)(.*)",k)
    if not m: return None
    rest=m[3].lower()
    mode="min" if ("min" in rest or (m[1].islower() and "maj" not in rest)) else "maj"
    return pc(m[1]+m[2]),mode
seen=Counter()
def label(rs,t):
    # latest label at or before t, by tick (a tie: the last)
    b=None
    for r in rs:
        if r.abs_tick is not None and r.abs_tick<=t and (b is None or r.abs_tick>=b.abs_tick): b=r
    return b
N=defaultdict(Counter); lost=[]; odd=[]
for i,(p,x) in I.items():
    B,A=rd(f"{S}/F/clicks_start/{i}.tsv"),rd(f"{S}/S/clicks_after/{i}.tsv")
    want=[tuple(map(int,l.split())) for l in open(f"{S}/P/clicks/{i}.txt") if l.strip()]
    assert [b[:2] for b in B]==[a[:2] for a in A]==want,(i,)
    q=P[p][x]; rs=None
    if p=="i": rs=D.load_wir_regions("C:/s/MS/tools/dcml/when_in_rome",q["stem"],score_root="C:/s/MS/tools/corpus")
    elif p=="ii": rs=D.parse_abc_harmonies_file(q["tsv"])
    n=N[p]; n["pieces"]+=1
    for b,a in zip(B,A):
        n["clicks"]+=1; cb,rb,kb,qb=shown(b[2]); ca,ra,ka,qa=shown(a[2])
        n["text changed"]+=b[2]!=a[2]; n["chord or key changed, all"]+=(cb,kb)!=(ca,ka)
        n["none before"]+=cb is None; n["none after"]+=ca is None; n["lost"]+=cb is not None and ca is None; n["gained"]+=cb is None and ca is not None
        n["empty text before"]+=b[2]==""; n["empty text after"]+=a[2]==""
        if cb and ca:
            n["both"]+=1; n["both: chord or key"]+=(cb,kb)!=(ca,ka); n["both: chord"]+=cb!=ca; n["both: root"]+=rb!=ra; n["both: key"]+=kb!=ka
        if rs is None or ca is None: continue
        r=label(rs,b[0])
        if r is None: n["no label at tick"]+=1; continue
        k=lkey(r.local_key); seen[r.local_key]+=1
        if r.root_pc is None: n["no root label"]+=1; continue
        for nm,u,v,g in (("root",rb,ra,r.root_pc),("key",qb,qa,k)):
            if cb:
                n[nm+" n"]+=1; n[nm+" ok before"]+=u==g; n[nm+" ok after"]+=v==g; n[nm+" right->wrong"]+=u==g!=v; n[nm+" wrong->right"]+=u!=g==v
            else: n[nm+" gained n"]+=1; n[nm+" gained ok"]+=v==g
            # whole population, no reading counted wrong
            n[nm+" all n"]+=1; n[nm+" all ok before"]+=bool(cb) and u==g; n[nm+" all ok after"]+=v==g
for p in N:
    print("==",p)
    for k,v in N[p].items(): print("  ",k,v)
    for c in ("root","key"):
        n=N[p]
        if n[c+" n"]: print("  %s %% before %.2f after %.2f | gained %.2f | incl. empties before %.2f after %.2f"%(c,100*n[c+" ok before"]/n[c+" n"],100*n[c+" ok after"]/n[c+" n"],100*n[c+" gained ok"]/max(1,n[c+" gained n"]),100*n[c+" all ok before"]/n[c+" all n"],100*n[c+" all ok after"]/n[c+" all n"]))
print(seen.most_common(30))
