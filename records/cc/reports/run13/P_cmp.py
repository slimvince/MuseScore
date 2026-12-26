"""usage: cmp.py <before dir> <after dir> [--tones]   Byte comparison of drive.py outputs. The region-tone column of REG lines (an
internal value, not written) is left out unless --tones; the driver's own cause columns (REG last, STR) stay in."""
import os,sys,collections
b,a=sys.argv[1:3]; tones="--tones" in sys.argv; tot=collections.Counter(); diff=[]
fs=sorted(f for f in os.listdir(b) if f.endswith(".tsv")); assert fs==sorted(f for f in os.listdir(a) if f.endswith(".tsv")),"file lists differ"
def rd(p):
    L=open(p,encoding="utf-8").read().split("\n")
    if not tones: L=["\t".join(x if k!=4 else "" for k,x in enumerate(l.split("\t"))) if l.startswith("REG\t") else l for l in L]
    return L
for f in fs:
    x,y=rd(f"{b}/{f}"),rd(f"{a}/{f}"); tot["files"]+=1
    for l in x: tot[l.split("\t")[0]]+=1
    if x!=y:
        k=collections.Counter(l.split("\t")[0] for l in set(x)^set(y)); diff.append((f,dict(k))); tot["DIFFERENT files"]+=1
jb=b+"/json"
if os.path.isdir(jb):
    for f in sorted(os.listdir(jb)):
        if not f.endswith(".json"): continue
        tot["json"]+=1
        if open(f"{jb}/{f}","rb").read()!=open(f"{a}/json/{f}","rb").read(): diff.append(("json/"+f,"bytes")); tot["DIFFERENT json"]+=1
print(dict(tot)); print("ALL EQUAL" if not diff else "DIFFERENT:"); [print(d) for d in diff]; sys.exit(1 if diff else 0)
