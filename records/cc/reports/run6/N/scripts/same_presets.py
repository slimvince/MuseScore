"""same_presets.py <per_chorale.json> <d1_d2_figures.json> — are the three presets' per-chorale sums and
figures identical?"""
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))["presets"]
f = json.load(open(sys.argv[2], encoding="utf-8"))["presets"]
print("per-chorale identical:", d["baroque"] == d["jazz"] == d["default"])
print("figures identical:", f["baroque"]["figures"] == f["jazz"]["figures"] == f["default"]["figures"])
