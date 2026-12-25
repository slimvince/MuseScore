import os,sys
for p in sys.argv[1:]:
    n=0
    print('==',p)
    for e in sorted(os.scandir(p),key=lambda e:e.name)[:80]:
        print('  ',e.name, 'D' if e.is_dir() else e.stat().st_size)
    print('  total',len(os.listdir(p)))
