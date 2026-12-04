import io
import re

src = io.open("work/fxtxt/src/font_cjk8.c", encoding="utf-8", errors="surrogateescape").read()
head = src[:src.index("{")]
vals = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", src[src.index("{"):])]
assert len(vals) % 8 == 0
rows8 = [vals[i * 8 + 7] for i in range(len(vals) // 8)]
assert not any(rows8), "some glyph uses the 8th row"

lines = []
for g in range(len(vals) // 8):
    row = vals[g * 8: g * 8 + 7]
    lines.append("\t" + ", ".join("0x%02X" % v for v in row) + ",	/* %d */" % g)

head = head.replace("[FONT_GLYPHS][8]", "[FONT_GLYPHS][7]")
out = head + "{\n" + "\n".join(lines) + "\n};\n"
io.open("work/fxtxt/src/font_cjk8.c", "w", encoding="utf-8", errors="surrogateescape", newline="").write(out)
print("glyphs", len(vals) // 8, "bytes", (len(vals) // 8) * 7)
