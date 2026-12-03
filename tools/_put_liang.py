import io
import re
import sys

from PIL import Image

PNG = "liang_C1BB_8x8.png"
FONT = "work/fxtxt/src/font_cjk8.c"
MARK = "font_cjk8[FONT_GLYPHS][8]"

im = Image.open(PNG).convert("L")
w, h = im.size
bits = []
for y in range(8):
    v = 0
    for x in range(8):
        if x < w and y < h and im.getpixel((x, y)) < 128:
            v |= 0x80 >> x
    bits.append(v)

print("source %dx%d ->" % (w, h), " ".join("%02X" % b for b in bits))
for v in bits:
    print("   " + "".join("#" if v & (0x80 >> i) else "." for i in range(8)))

hi, lo = "粱".encode("gb2312")
idx = (hi - 0xA1) * 94 + (lo - 0xA1)

text = io.open(FONT, encoding="utf-8", errors="surrogateescape").read()
body = text.index("{", text.index(MARK)) + 1
hits = [(m.start(), int(m.group(1), 16))
        for m in re.finditer(r"0[xX]([0-9a-fA-F]{2})", text[body:])]
start = body + hits[idx * 8][0]

lit = ", ".join("0x%02X" % b for b in bits)
assert text[start:start + 6].startswith("0x"), text[start:start + 20]
end = start
for _ in range(8):
    nxt = text.index(",", end)
    end = nxt + 1
    while text[end] in " \r\n\t":
        end += 1
    if text[end:end + 2] in ("0x", "0X"):
        continue
    break
old = text[start:end].rstrip(", \r\n\t")
new = lit
text = text[:start] + new + text[end - 1:] if False else text[:start] + new + text[end:]
io.open(FONT, "w", encoding="utf-8", errors="surrogateescape", newline="").write(text)
print("wrote 粱 (index %d) as" % idx, lit)
