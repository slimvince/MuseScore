"""Replay the edit list's edits, in number order, onto copies of the specification files.

Usage: python3 -I replay.py <edit_list.md> <source_dir> <out_dir>
Each edit: '### Edit N', a '**File:**' line, 'Current text:' and 'New text:' each followed by a ```` fenced block.
Each current text must be found exactly once in its file as the earlier edits leave it.
Prints per file: git blob, bytes, line feeds.
"""
import hashlib, os, re, sys

el, src, out = sys.argv[1:4]
text = open(el, encoding="utf-8", newline="").read()
body = text[text.index("\n## 2. The edits"):]
parts = re.split(r"\n(?=### Edit \d+ )", body)
edits = []
for p in parts:
    m = re.match(r"### Edit (\d+) ", p)
    if not m:
        continue
    n = int(m.group(1))
    fm = re.search(r"\*\*File:\*\* `([^`]+)`", p)
    blocks = re.findall(r"\n(Current text|New text):\s*\n\s*\n````[^\n]*\n(.*?)\n````", p, re.S)
    d = dict(blocks)
    assert fm and "Current text" in d and "New text" in d and len(blocks) == 2, ("parse", n, len(blocks))
    edits.append((n, fm.group(1), d["Current text"], d["New text"]))
nums = [e[0] for e in edits]
assert nums == list(range(1, len(nums) + 1)), nums
files = {}
for n, f, cur, new in edits:
    if f not in files:
        files[f] = open(os.path.join(src, f), encoding="utf-8", newline="").read()
    c = files[f].count(cur)
    if c != 1:
        sys.exit(f"Edit {n}: current text found {c} times in {f}")
    files[f] = files[f].replace(cur, new, 1)
os.makedirs(out, exist_ok=True)
print("edits:", len(edits))
for f, s in files.items():
    b = s.encode("utf-8")
    open(os.path.join(out, f), "wb").write(b)
    h = hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
    print(f, h, len(b), b.count(b"\n"))
