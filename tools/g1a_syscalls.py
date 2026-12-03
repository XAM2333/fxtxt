import struct
import sys
from collections import Counter

FILES = ["GEOMETRY.g1a", "EREADER.G1A", "PROB.g1a", "DL22P.G1A", "PHYSIUM.g1a", "fxTap.g1a"]


def words(b):
    out = Counter()
    for i in range(0, len(b) - 4, 4):
        v = struct.unpack_from(">I", b, i)[0]
        if 0x80000000 <= v <= 0x8FFFFFFF:
            out[v] += 1
    return out


data = {}
for f in FILES:
    b = open(f, "rb").read()
    data[f] = words(b)
    print("%-14s %7d bytes  %4d os-ish literals" % (f, len(b), sum(data[f].values())))

allv = set()
for f in FILES:
    allv |= set(data[f])
print("\n%d distinct addresses" % len(allv))

geo = set(data["GEOMETRY.g1a"])
ee = set(data["EREADER.G1A"])
pr = set(data["PROB.g1a"])

print("\nGEOMETRY only (candidate usb/open-dialog code paths):")
for v in sorted(geo - ee - pr)[:40]:
    print("   %08X  x%d" % (v, data["GEOMETRY.g1a"][v]))
print("\nEREADER+PROB share, GEOMETRY lacks:")
for v in sorted((ee & pr) - geo)[:20]:
    print("   %08X" % v)
print("\nshared by all three:", len(geo & ee & pr))
