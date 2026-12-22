"""List a folder's immediate entries (dirs marked /), with file counts for subdirs. Usage: lsdir.py <path> [depth]"""
import os, sys
p = sys.argv[1]
depth = int(sys.argv[2]) if len(sys.argv) > 2 else 1


def walk(d, lvl):
    try:
        ents = sorted(os.listdir(d))
    except OSError as e:
        print("ERR", e); return
    for e in ents:
        fp = os.path.join(d, e)
        if os.path.isdir(fp):
            n = sum(len(f) for _, _, f in os.walk(fp))
            print("  " * lvl + e + "/  (" + str(n) + " files)")
            if lvl + 1 < depth:
                walk(fp, lvl + 1)
        else:
            if lvl < 2 or len(ents) < 30:
                print("  " * lvl + e)
    if lvl >= 2 and len(ents) >= 30:
        print("  " * lvl + f"... {len(ents)} entries")


walk(p, 0)
