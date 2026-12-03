import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
lines = io.open("work/fxtxt/src/main.c", encoding="utf-8",
                errors="surrogateescape").read().split("\n")


def find(pat):
    for i, l in enumerate(lines):
        if re.search(pat, l):
            return i + 1
    return -1


def dump(a, b, tag=""):
    print("=== %s  %d..%d" % (tag, a, b))
    for i in range(a - 1, min(b, len(lines))):
        print("%5d %s" % (i + 1, lines[i]))


n = find(r"^static void draw_name\(void\)")
dump(n, n + 42, "draw_name")
n = find(r"fk_act\[FS_N\]")
if n < 0:
    n = find(r"static unsigned char fk_act")
dump(n - 4, n + 26, "fk tables")
n = find(r"int next_icon")
dump(n - 6, n + 12, "next_icon")
n = find(r"int ncand = py_candidates\(\)")
dump(n - 3, n + 40, "candidates")
n = find(r"static void set_phrase_commit\(void\)")
dump(n, n + 30, "phrase commit")
n = find(r"int ime_find")
dump(n - 2, n + 22, "ime_find")
