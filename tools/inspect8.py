import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = io.open("work/fxtxt/src/main.c", encoding="utf-8",
            errors="surrogateescape").read()
lines = t.split("\n")
for i, l in enumerate(lines):
    if "mode = MODE_NAME" in l or "set_phrs[set_phr_n]" in l or "SET_PHR_MAX" in l:
        print("%5d %s" % (i + 1, l.rstrip()))
