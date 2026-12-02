import io
import re

from PIL import Image

PNG = "liang_C1BB_8x8.png"
FONT = "work/fxtxt/src/font_cjk8.c"
MARK = "font_cjk8[FONT_GLYPHS][8]"

im = Image.open(PNG)
if im.mode in ("RGBA", "LA", "P"):
    im = im.convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    im = Image.alpha_composite(bg, im)
im = im.convert("L")
w, h = im.size

# a 7x7 drawing is the real glyph size; pad one pixel on right and bottom
bits = []
for y in range(8):
    v = 0
    for x in range(8):
        if x < w and y < h and im.getpixel((x, y)) < 128:
            v |= 0x80 >> x
    bits.append(v)

print("source %dx%d, transparent pixels count as paper" % (w, h))
for v in bits:
    print("   " + "".join("#" if v & (0x80 >> i) else "." for i in range(8)))

hi, lo = "粱".encode("gb2312")
idx = (hi - 0xA1) * 94 + (lo - 0xA1)

text = io.open(FONT, encoding="utf-8", errors="surrogateescape").read()
body = text.index("{", text.index(MARK)) + 1
hits = [(m.start(), m.end()) for m in re.finditer(r"0[xX][0-9a-fA-F]{2}", text[body:])]
start = body + hits[idx * 8][0]
end = body + hits[idx * 8 + 7][1]
lit = ", ".join("0x%02X" % b for b in bits)
text = text[:start] + lit + text[end:]
io.open(FONT, "w", encoding="utf-8", errors="surrogateescape", newline="").write(text)
print("written:", lit)
