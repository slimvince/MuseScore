"""uread.py <Ucheck>: every region whose reading (bounds, key, chord) differs, per differing score."""
import json,sys,os
out=sys.argv[1]
def walk(a,b,p=""):
    if type(a)!=type(b): yield p,a,b
    elif isinstance(a,dict):
        for k in sorted(set(a)|set(b)): yield from walk(a.get(k),b.get(k),p+"."+k)
    elif isinstance(a,list):
        if len(a)!=len(b): yield p+".len",len(a),len(b)
        for i,(x,y) in enumerate(zip(a,b)): yield from walk(x,y,f"{p}[{i}]")
    elif a!=b: yield p,a,b
for f in sorted(os.listdir(out+"/after")):
    if not f.endswith(".json"): continue
    g=out+"/before/"+f
    if not(os.path.exists(g+".ok") and os.path.exists(out+"/after/"+f+".ok")): continue
    a,b=open(g,encoding="utf8").read(),open(out+"/after/"+f,encoding="utf8").read()
    if a==b: continue
    A,B=json.loads(a),json.loads(b)
    d=list(walk(A,B)); print(f,len(d),"fields differ")
    from collections import Counter
    import re
    print("  fields:",Counter(re.sub(r"\[\d+\]","[]",x[0]) for x in d).most_common(40))
    regs=sorted({int(m.group(1)) for x in d for m in [re.match(r"\.regions\[(\d+)\]",x[0])] if m})
    R="regions"
    if R in A:
        print("  regions",len(A[R]),len(B[R]),"indices",regs[:40])
        for i in regs[:12]: print("   -",json.dumps(A[R][i])[:900]); print("   +",json.dumps(B[R][i])[:900])
