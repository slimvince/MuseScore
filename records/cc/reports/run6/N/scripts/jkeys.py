"""jkeys.py <json>... : print the top-level keys and second-level keys of JSON files."""
import json, sys
for p in sys.argv[1:]:
    d = json.load(open(p, encoding='utf-8'))
    print(p, type(d).__name__, list(d.keys())[:40] if isinstance(d, dict) else len(d))
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, dict):
                print('   ', k, list(v.keys())[:20])
            elif isinstance(v, list):
                print('   ', k, 'list', len(v), (str(v[0])[:200] if v else ''))
            else:
                print('   ', k, str(v)[:200])
