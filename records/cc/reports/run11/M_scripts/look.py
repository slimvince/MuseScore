"""look.py - list folders (name, size) or show the head of files outside the repository. usage: look.py ls|head PATH..."""
import sys
from pathlib import Path
for a in sys.argv[2:]:
    p = Path(a)
    if sys.argv[1] == "ls":
        c = sorted(p.iterdir()) if p.exists() else []
        print(f"== {a}: {len(c) if p.exists() else 'ABSENT'}")
        for x in c[:40]:
            print("  ", x.name + ("/" if x.is_dir() else ""), x.stat().st_size if x.is_file() else len(list(x.iterdir())))
    else:
        t = p.read_text(encoding="utf-8", errors="replace").splitlines()
        print(f"== {a}: {len(t)} lines")
        for x in t[:12]:
            print("  ", x[:900])
