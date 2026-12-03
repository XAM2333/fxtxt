import hashlib
import os
import re

ROOT = r"E:\fxtxtviewer"
NAMES = ["DL22P.G1A", "EREADER.G1A", "PHYSIUM.g1a", "PROB.g1a", "PythonEx.g1a",
         "fxTap.g1a", "GEOMETRY.g1a", os.path.join("out", "FXTXT.G1A"),
         os.path.join("ref", "pkg", "examples", "prebuilt", "counter-c", "addin.g1a")]

KEYWORDS = ["gint", "fxlink", "usb", "USB", "osmenu", "setrestart", "MENU",
            "out of memory", "BFile", "fx-", "GINT"]

for n in NAMES:
    p = os.path.join(ROOT, n)
    if not os.path.exists(p):
        print(n, "MISSING")
        continue
    b = open(p, "rb").read()
    hdr = b[:16].hex()
    strings = re.findall(rb"[\x20-\x7e]{5,}", b)
    txt = [s.decode("ascii", "replace") for s in strings]
    hits = {}
    for k in KEYWORDS:
        c = sum(1 for s in txt if k in s)
        if c:
            hits[k] = c
    print("%-46s %7d  sha1 %s  hdr %s" % (n, len(b), hashlib.sha1(b).hexdigest()[:8], hdr))
    print("   hits:", hits)
