import sys
# python -I cmp_text.py <file> <expected file>: exit 0 only if the two files are equal once carriage returns are removed
a = open(sys.argv[1], "rb").read().replace(b"\r", b""); b = open(sys.argv[2], "rb").read().replace(b"\r", b"")
print("equal" if a == b else "DIFFER"); sys.exit(a != b)
