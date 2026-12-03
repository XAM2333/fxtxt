import io
import re

M = "work/fxtxt/src/main.c"
t = io.open(M, encoding="utf-8", errors="surrogateescape").read()


def sub(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, n, old[:60])
    t = t.replace(old, new, n)


sub("#define CLIP_MAX 256", "#define CLIP_MAX 64")

for m in re.finditer(r"[^\n]*SEL_MAX[^\n]*\n", t):
    print("SEL_MAX:", m.group(0).strip())

t2 = re.sub(r"static uint16_t sel_buf\[SEL_MAX\];[^\n]*\n", "", t)
if t2 != t:
    t = t2
    print("removed sel_buf")
t2 = re.sub(r"#define SEL_MAX 64[^\n]*\n", "", t)
if t2 != t:
    t = t2
    print("removed SEL_MAX define")

io.open(M, "w", encoding="utf-8", errors="surrogateescape", newline="").write(t)
