"""What G-1 changes in (ii)'s tallies: root and local key must not move; the numeral's exact duration may."""
import pickle,sys
a,b=(pickle.load(open(p,'rb')) for p in sys.argv[1:3]); assert a.keys()==b.keys()
o=[f'{len(a)} graded readings']; ok=True
for n,i in (('root agree',0),('root disagree',1),('numeral agree',2),('numeral disagree',3),('local key agree',4),('local key disagree',5)):
    c=sum(a[k][i]!=b[k][i] for k in a); o.append(f'{n}: {c} readings change; total ticks {sum(v[i] for v in a.values())} -> {sum(v[i] for v in b.values())}')
    if i not in (2,3): ok&=c==0
o.append('OVERALL: '+('PASS (root and local key unchanged)' if ok else 'FAIL')); open(sys.argv[3],'w',encoding='utf-8').write('\n'.join(o)+'\n'); print('\n'.join(o))
