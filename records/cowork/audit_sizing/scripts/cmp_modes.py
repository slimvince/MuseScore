import sys, os, json
# python -I cmp_modes.py <dir before> <dir after>: exit 0 only if both folders hold the same file names and every file is
# byte-equal, except manifest.json, compared as JSON without its field script_blob_sha
a, b = sys.argv[1], sys.argv[2]
fa, fb = sorted(os.listdir(a)), sorted(os.listdir(b))
bad = [] if fa == fb else ["file names differ: %s / %s" % (fa, fb)]
for f in fa:
    if f not in fb: continue
    if f == "manifest.json":
        ja = json.load(open(os.path.join(a, f), encoding="utf-8")); jb = json.load(open(os.path.join(b, f), encoding="utf-8"))
        ja.pop("script_blob_sha", None); jb.pop("script_blob_sha", None)
        if ja != jb: bad.append(f)
    elif open(os.path.join(a, f), "rb").read() != open(os.path.join(b, f), "rb").read():
        bad.append(f)
print("files", len(fa), "differences", len(bad), *bad)
sys.exit(1 if bad else 0)
