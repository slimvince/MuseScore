"""cmp_dirs.py <dirA> <dirB> — compare the files of two folders byte for byte after CRLF->LF.
Prints each file's verdict and 'ALL IDENTICAL' or 'DIFFER'."""
import os, sys
a, b = sys.argv[1], sys.argv[2]
fa, fb = set(os.listdir(a)), set(os.listdir(b))
ok = fa == fb
if fa != fb:
    print("only in A:", sorted(fa - fb)); print("only in B:", sorted(fb - fa))
for f in sorted(fa & fb):
    x = open(os.path.join(a, f), 'rb').read().replace(b'\r\n', b'\n')
    y = open(os.path.join(b, f), 'rb').read().replace(b'\r\n', b'\n')
    same = x == y
    ok &= same
    print(("same  " if same else "DIFF  ") + f, len(x), len(y))
print("ALL IDENTICAL" if ok else "DIFFER")
