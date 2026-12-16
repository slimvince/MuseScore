import sys, json, hashlib, subprocess
# python -I cmp_manifest.py <manifest.json> <expected sha1>: exit 0 only if the manifest, with head_commit checked to be
# the current commit and then set to "X", serializes to the expected sha1
m = json.load(open(sys.argv[1], encoding="utf-8"))
head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
ok_head = m.get("head_commit") == head
m["head_commit"] = "X"
h = hashlib.sha1(json.dumps(m, sort_keys=True).encode("utf-8")).hexdigest()
print("head_commit", "is the current commit" if ok_head else "DIFFERS", "content", h)
sys.exit(0 if ok_head and h == sys.argv[2] else 1)
