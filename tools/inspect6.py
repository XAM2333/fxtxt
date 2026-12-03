import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
lines = io.open("work/fxtxt/src/main.c", encoding="utf-8",
                errors="surrogateescape").read().split("\n")


def find(pat, start=0):
    for i in range(start, len(lines)):
        if re.search(pat, lines[i]):
            return i + 1
    return -1


def dump(a, b, tag=""):
    print("=== %s  %d..%d" % (tag, a, b))
    for i in range(a - 1, min(b, len(lines))):
        print("%5d %s" % (i + 1, lines[i]))


n = find(r"static void set_phrase_commit\(void\)")
dump(n, n + 34, "phrase commit")
n = find(r"mode = MODE_NAME")
dump(n - 12, n + 4, "open name (first)")
for i, l in enumerate(lines):
    if "name_rename = 1" in l or "name_rename = 0" in l:
        print("%5d %s" % (i + 1, l))
