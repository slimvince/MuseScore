"""usage: goldens14.py <start dir> <end dir>   the end goldens are the start goldens without the four named layers, nothing else"""
import json,os,sys,collections
a,b=sys.argv[1:]; gone=collections.Counter()
def strip(o,path=""):
    if isinstance(o,dict):
        r={}
        for k,v in o.items():
            if k in("implode","keyAreas") and path=="" or k=="tickLocal" or (k=="key" and path.startswith("/annotation")):
                gone[(path.split("/")[1] if path else "top",k)]+=1; continue
            r[k]=strip(v,path+"/"+k)
        return r
    if isinstance(o,list): return [strip(x,path) for x in o]
    return o
fa,fb=sorted(os.listdir(a)),sorted(os.listdir(b)); print("same file names",fa==fb); bad=0
for f in fb:
    x=json.load(open(a+"/"+f,encoding="utf-8")); y=json.load(open(b+"/"+f,encoding="utf-8"))
    print(f,"top-level start",list(x),"end",list(y)); s=strip(x)
    ok=json.dumps(s)==json.dumps(y); bad+=not ok; print("  EQUAL after removal" if ok else "  DIFFERENT")
print(dict(gone)); print("GOLDENS OK" if not bad and fa==fb else "GOLDENS DIFFER"); sys.exit(bool(bad))
