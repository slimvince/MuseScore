import json, sys, glob, os
def load(d):
    fs=[f for f in glob.glob(os.path.join(d,"**","*80.8*"),recursive=True) if "diagnose" in f.replace("\\","/")]
    print(fs)
    t=open(fs[0],encoding="utf-8",errors="replace").read()
    try: return json.loads(t)
    except Exception as e:
        i=t.find('"diagnose_measures"'); print("raw",e,len(t)); return t
a,b=load(sys.argv[1]),load(sys.argv[2])
def blocks(x):
    x=x["diagnose_measures"] if isinstance(x,dict) else x
    return x if isinstance(x,list) else x.get("measures",x)
A,B=blocks(a),blocks(b)
if isinstance(A,dict): A=list(A.values()) if not isinstance(list(A.values())[0],str) else [A]; 
if isinstance(B,dict): B=list(B.values())
print(type(A),len(A),len(B)); 
strip=lambda r:{k:v for k,v in r.items() if k not in("occurrence","occurrences")}
key=lambda r:[(k,r[k]) for k in r if not isinstance(r[k],(list,dict))][:9]
for i,x in enumerate(B): print("B",i,str(key(x))[:260])
for i,x in enumerate(A):
    m=[j for j,y in enumerate(B) if strip(y)==strip(x)]
    print("A",i,"equal to B",m,str(key(x))[:260])
