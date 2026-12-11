import io
import re

src = io.open("work/fxtxt/src/pinyin.c", encoding="utf-8", errors="surrogateescape").read()


def grab(name):
    i = src.index("const unsigned short %s[" % name)
    j = src.index("};", i)
    body = src[src.index("{", i): j]
    return [int(x) for x in re.findall(r"\d+", body)]


start = grab("py_start")
glyph = grab("py_glyph")
base = [glyph[start[s]] for s in range(len(start) - 1)]
delta = [0] * len(glyph)
for s in range(len(start) - 1):
    a, b = start[s], start[s + 1]
    for i in range(a + 1, b):
        d = glyph[i] - glyph[i - 1]
        assert 0 <= d < 256, (s, i, d)
        delta[i] = d
print("max delta", max(delta), "charts", len(glyph))

# keep the header lines, replace the glyph table with base + delta
head = src[:src.index("const unsigned short py_start[")]
start_tbl = src[src.index("const unsigned short py_start["):src.index("};", src.index("const unsigned short py_start[")) + 2]


def arr(tname, typ, vals, per=16):
    out = []
    for i in range(0, len(vals), per):
        out.append("\t" + ", ".join(str(v) for v in vals[i:i + per]) + ",")
    return "const %s %s[%d] = {\n%s\n};\n" % (typ, tname, len(vals), "\n".join(out))


out = head + start_tbl + "\n"
out += arr("py_base", "unsigned short", base)
out += "\n" + arr("py_delta", "unsigned char", delta)
io.open("work/fxtxt/src/pinyin.c", "w", encoding="utf-8", errors="surrogateescape", newline="").write(out)
print("new pinyin.c", len(out))
