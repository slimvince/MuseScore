import sys,re
for a in sys.argv[1:]:
    p,_,n=a.partition('@'); n=int(n or 9000)
    print('=====',p); print(open(p,encoding='utf-8',errors='replace').read()[:n])
