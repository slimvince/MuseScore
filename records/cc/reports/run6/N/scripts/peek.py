"""peek.py <file> [nbytes] : print the first nbytes of a file; tsvcol mode: peek.py --tsvcol <file> <col> prints value counts"""
import sys, collections, csv
if sys.argv[1] == '--tsvcol':
    rows = list(csv.DictReader(open(sys.argv[2], encoding='utf-8'), delimiter='\t'))
    c = collections.Counter(r.get(sys.argv[3]) for r in rows)
    print(len(rows), 'rows'); print(c.most_common(20))
else:
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    print(open(sys.argv[1], encoding='utf-8', errors='replace').read(n))
