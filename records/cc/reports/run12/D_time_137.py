"""Time chorale 137 with D's timing.py through a copy with a plain name: d_timing.exe cannot open a path with an o-umlaut."""
import hashlib, os, shutil, sys
SP = "C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/D"
sys.path.insert(0, SP)
import timing
j = next(i for i, x in enumerate(timing.JOBS) if x[1] == "bach_chorale_137")
kind, name, src = timing.JOBS[j]
os.makedirs(SP + "/plain", exist_ok=True)
dst = SP + "/plain/bach_chorale_137.mscx"
shutil.copyfile(src, dst)
h = [hashlib.sha256(open(p, "rb").read()).hexdigest() for p in (src, dst)]
assert h[0] == h[1]; print("same bytes", h[0])
timing.JOBS[j] = (kind, name, dst)
sys.exit(timing.run({name}))
