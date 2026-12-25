"""Compare two a8 summary.json files key by key and check the second against run 10's G-1 figures.
usage: check_a8.py <before dir> <after dir>   exit 0 iff the after figures equal run 10's and nothing else moved"""
import json
import sys

RUN10 = {"b_rn_agree": 5858160, "scored_dur": 8078400, "bucket_dur.exact": 4319760, "bucket_dur.partial": 1538400,
         "bucket_dur.key_disagree": 1047960, "bucket_dur.quality_disagree": 90720}
MAY_MOVE = {"b_rn_agree", "b_rn_dis", "bucket_dur.exact", "bucket_dur.partial", "bucket_dur.key_disagree",
            "bucket_dur.quality_disagree"}


def flat(d, p=""):
    out = {}
    for k, v in d.items():
        out.update(flat(v, f"{p}{k}\0")) if isinstance(v, dict) else out.__setitem__(p + k, v)
    return out


b, a = (json.load(open(f"{d}/summary.json", encoding="utf-8")) for d in sys.argv[1:3])
ok = list(b) == list(a)
for preset in a:
    fb, fa = flat(b[preset]), flat(a[preset])
    print(f"== {preset}")
    for k in sorted(set(fb) | set(fa)):
        if fb.get(k) != fa.get(k):
            name = k.replace("agg\0", "", 1).replace("\0", ".")
            allowed = name in MAY_MOVE
            ok &= allowed
            print(f"  moved {name}: {fb.get(k)} -> {fa.get(k)}{'' if allowed else '   NOT EXPECTED'}")
    agg = flat(a[preset]["agg"])
    for name, want in RUN10.items():
        got = agg.get(name.replace(".", "\0"))
        ok &= got == want
        print(f"  {name}: {got} run 10: {want} {'equal' if got == want else 'DIFFERENT'}")
    print(f"  RN agree {100 * a[preset]['agg']['b_rn_agree'] / a[preset]['agg']['scored_dur']:.3f} %"
          f" (before {100 * b[preset]['agg']['b_rn_agree'] / b[preset]['agg']['scored_dur']:.3f} %)")
print("RESULT:", "EQUAL TO RUN 10, NOTHING ELSE MOVED" if ok else "DIFFERENT")
sys.exit(0 if ok else 1)
