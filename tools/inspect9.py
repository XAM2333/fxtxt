import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = io.open("work/fxtxt/src/main.c", encoding="utf-8",
            errors="surrogateescape").read()
lines = t.split("\n")


def span(name):
    i = t.index(name)
    j = t.index("\n{", i)
    d = 0
    k = j
    while True:
        if t[k] == "{":
            d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0:
                return i, k + 1
        k += 1


for name in ("static void draw_next_icon(int x, int y)", "static void text_newline(void)"):
    a, b = span(name)
    ln = t.count("\n", 0, a) + 1
    print("=== %s  (line %d)" % (name, ln))
    print(t[a:b])

a = t.index("crow = row_of_cell(ccell)")
print("=== caret row logic")
print(t[a - 500:a + 220])
