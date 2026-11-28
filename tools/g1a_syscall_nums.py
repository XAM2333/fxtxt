import re
import subprocess
from collections import Counter

OD = r"ref\pkg3\FxStudio-0.2.0-win-x64\sdk\native\bin\sh-elf-objdump.exe"
BASE = 0x300000
START = 0x60
TRAMP = 0x80010070

L = re.compile(r"^\s*([0-9a-f]+):\s+([0-9a-f]{2})\s+([0-9a-f]{2})\s+(\S.*)")
ML = re.compile(r"mov\.l\s+0x[0-9a-f]+,r(\d+)\s+!\s+([0-9a-f]+)")
MI = re.compile(r"mov\s+#(-?\w+),r0")
C = re.compile(r"(?:jsr|jmp)\s+@r(\d+)")


def scan(path):
    data = open(path, "rb").read()
    open(".tmp/dd.bin", "wb").write(data[START:])
    out = subprocess.run(
        [OD, "-D", "-b", "binary", "-m", "sh",
         "--adjust-vma=0x%x" % (BASE + START), ".tmp/dd.bin"],
        capture_output=True, text=True, errors="replace").stdout
    ins, lit, sites = [], {}, []
    for ln in out.splitlines():
        m = L.match(ln)
        if not m:
            continue
        s = m.group(4)
        mm = ML.match(s)
        if mm:
            lit[int(mm.group(1))] = int(mm.group(2), 16)
            ins.append(s)
            continue
        mc = C.match(s)
        if mc:
            ins.append(s)
            if lit.get(int(mc.group(1))) == TRAMP:
                fn = None
                for t in reversed(ins[-16:]):
                    q = MI.match(t)
                    if q:
                        g = q.group(1)
                        fn = int(g, 16) if g.startswith("0x") else int(g)
                        break
                    q = ML.match(t)
                    if q and int(q.group(1)) == 0:
                        fn = int(q.group(2), 16)
                        break
                sites.append((int(m.group(1), 16), fn))
            continue
        ins.append(s)
    return sites


files = ["EREADER.G1A", "PROB.g1a", "GEOMETRY.g1a", "DL22P.G1A"]
res = {}
for f in files:
    s = scan(f)
    res[f] = s
    print("%-14s call sites %4d  resolved %4d" %
          (f, len(s), sum(1 for _, v in s if v is not None)))

print("\nfunc      ERE  PRO  GEO  DL2")
counters = {f: Counter(v for _, v in res[f] if v is not None) for f in files}
keys = sorted(set().union(*[set(c) for c in counters.values()]))
for k in keys:
    print("0x%04X   %3d  %3d  %3d  %3d" % (
        k, counters["EREADER.G1A"][k], counters["PROB.g1a"][k],
        counters["GEOMETRY.g1a"][k], counters["DL22P.G1A"][k]))

for f in ("EREADER.G1A", "PROB.g1a"):
    print("\n%s first 20:" % f)
    for a, v in res[f][:20]:
        print("  %06X  %s" % (a, "?" if v is None else "0x%04X" % v))
