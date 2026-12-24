import sys,os
a,b=sys.argv[1:3]
for f in ("diagnose-measures","dump-key-candidates"):
    A,B=os.path.join(a,f),os.path.join(b,f)
    na,nb=sorted(os.listdir(A)),sorted(os.listdir(B)); d=[n for n in na if n in nb and open(os.path.join(A,n),"rb").read().replace(b"\r\n",b"\n")!=open(os.path.join(B,n),"rb").read().replace(b"\r\n",b"\n")]
    print(f, len(na), "files, same names", na==nb, "differing", len(d), d)
