"""versions.py - the large scores' file format version, first bar and voice elements."""
import zipfile, re
import xml.etree.ElementTree as ET
from common import populations
for p in populations()["iii"]:
    z=zipfile.ZipFile(p["score"]); n=next(x for x in z.namelist() if x.endswith(".mscx") and "/" not in x)
    r=ET.fromstring(z.read(n)); s=r.find("Score"); st=s.findall("Staff")
    m=[x for x in st[0] if x.tag=="Measure"]
    nov=sum(1 for t in st for x in t.findall("Measure") if not x.findall("voice")); tot=sum(len(t.findall("Measure")) for t in st)
    print(r.get("version"),p["id"],"staves",len(st),"bars",len(m),"without voice",nov,"of",tot,"first",m[0].attrib,[c.tag for c in m[0]][:8])
