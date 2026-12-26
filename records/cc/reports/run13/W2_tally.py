"""usage: tally.py <before dir> <after dir>   written chords (one staff each) compared and changed, by voicing; other lines; region tones"""
import sys,os,collections
S="C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad/"
b,a=sys.argv[1:3]; W=set(open(S+"P/w_ids.txt",encoding="utf-8").read().split())
fs=sorted(f for f in os.listdir(b) if f.endswith(".tsv"))
def load(p):
    d=collections.defaultdict(list)
    for l in open(p,encoding="utf-8").read().split("\n"):
        x=l.split("\t"); d[x[0]].append(x[1:])
    assert "END" in d,p
    return d
T={g:collections.Counter() for g in ("38","51")}
sp=lambda s,k: ",".join(":".join(y.split(":")[:k]) for y in s.split(","))
for f in fs:
    x,y=load(f"{b}/{f}"),load(f"{a}/{f}"); c=collections.Counter()
    n=lambda d:{(q[0],q[1],q[2]):tuple(q[3:]) for q in d["NOTE"]}
    p,q=n(x),n(y)
    for k in set(p)|set(q):
        v=k[0].split(".")[1]; c["chords "+v]+=1; c["CHANGED "+v]+=p.get(k)!=q.get(k)
    for k in ("TXT","ANN","EMIT","REQ","STR","ERR"):
        c[k]+=len(x[k]); c["CHANGED "+k]+=x[k]!=y[k]
    assert len(x["REG"])==len(y["REG"]),f
    for r,s in zip(x["REG"],y["REG"]):
        c["regions"]+=1; c["CHANGED region bounds, key areas or old helper's own values"]+=r[:3]+r[4:]!=s[:3]+s[4:]
        c["CHANGED region pitches or spellings"]+=sp(r[3],2)!=sp(s[3],2); c["CHANGED region bass mark"]+=sp(r[3],2)==sp(s[3],2) and sp(r[3],3)!=sp(s[3],3)
        c["changed region weights (internal)"]+=r[3]!=s[3]
    i=f[:-4]; T["51"].update(c); T["51"]["scores"]+=1
    if i in W: T["38"].update(c); T["38"]["scores"]+=1
for g,c in T.items(): print(g,"scores:"); [print("  ",k,v) for k,v in sorted(c.items())]
