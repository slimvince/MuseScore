import clang.cindex as ci, sys, os, re, subprocess
STUB='/home/user/settle/stubs'
A=['-x','c++','-std=c++17','-resource-dir','/usr/lib/llvm-18/lib/clang/18','-Isrc','-Isrc/composing','-Isrc/engraving','-Isrc/notation','-I.','-I'+STUB,'-ferror-limit=0','-Wno-everything']
idx=ci.Index.create()
files=[l for l in subprocess.check_output(['git','ls-files','src/composing/'],text=True).split('\n') if l.endswith('.cpp') and '/tests/' not in l]
for it in range(40):
    created=0
    for f in files:
        tu=idx.parse(f,args=A)
        for d in tu.diagnostics:
            m=re.match(r"'(.+)' file not found",d.spelling)
            if m:
                p=os.path.join(STUB,m.group(1)); os.makedirs(os.path.dirname(p),exist_ok=True)
                if not os.path.exists(p): open(p,'w').close(); created+=1
    print('iter',it,'stubs created',created, flush=True)
    if not created: break
tot=0
for f in files:
    tu=idx.parse(f,args=A)
    e=[d for d in tu.diagnostics if d.severity>=3]; tot+=len(e)
    if e: print(len(e),f)
print('errors',tot)
