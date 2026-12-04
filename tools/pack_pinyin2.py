import io
import re

src = io.open("work/fxtxt/src/pinyin.c", encoding="utf-8", errors="surrogateescape").read()
i = src.index("const unsigned short py_glyph[")
j = src.index("};", i)
vals = [int(x) for x in re.findall(r"\d+", src[src.index("{", i):j])]
assert max(vals) < 8192, max(vals)

bits = []
for v in vals:
    for k in range(13):
        bits.append((v >> k) & 1)
packed = []
for k in range(0, len(bits), 8):
    byte = 0
    for n, b in enumerate(bits[k:k + 8]):
        byte |= b << n
    packed.append(byte)

lines = []
for k in range(0, len(packed), 16):
    lines.append("\t" + ", ".join("0x%02X" % b for b in packed[k:k + 16]) + ",")

body = ("/* 13 bit glyph indices, little endian bit order: 9185 * 13 / 8 bytes */\n"
        "const unsigned char py_packed[%d] = {\n%s\n};\n\n"
        "unsigned py_glyph_at(int i)\n"
        "{\n"
        "\tunsigned bit = (unsigned)i * 13u;\n"
        "\tint b = (int)(bit >> 3), sh = (int)(bit & 7);\n"
        "\tunsigned v = py_packed[b] | ((unsigned)py_packed[b + 1] << 8);\n"
        "\tif (sh > 3)\n"
        "\t\tv |= (unsigned)py_packed[b + 2] << 16;\n"
        "\treturn (v >> sh) & 0x1FFFu;\n"
        "}\n" % (len(packed), "\n".join(lines)))

out = src[:i] + body + src[j + 2:]
io.open("work/fxtxt/src/pinyin.c", "w", encoding="utf-8", errors="surrogateescape", newline="").write(out)

h = io.open("work/fxtxt/src/pinyin.h", encoding="utf-8", errors="surrogateescape").read()
h = h.replace("extern const unsigned short py_glyph[PY_CHARS];",
              "extern const unsigned char py_packed[];\nunsigned py_glyph_at(int i);")
io.open("work/fxtxt/src/pinyin.h", "w", encoding="utf-8", errors="surrogateescape", newline="").write(h)

m = io.open("work/fxtxt/src/main.c", encoding="utf-8", errors="surrogateescape").read()
before = m.count("py_glyph[")
m = m.replace("py_glyph[i] == g", "py_glyph_at(i) == g")
m = m.replace("py_glyph[base + i]", "py_glyph_at(base + i)")
io.open("work/fxtxt/src/main.c", "w", encoding="utf-8", errors="surrogateescape", newline="").write(m)
print("packed", len(packed), "bytes, refs before", before, "after", m.count("py_glyph["))
