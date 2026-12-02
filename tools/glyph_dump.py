"""Dump the 8x8 dot matrix of any GB2312 character used by FXTXT.

    python tools\\glyph_dump.py 梁 粱
    python tools\\glyph_dump.py 梁 粱 --png out.png

The table lives in work/fxtxt/src/font_cjk8.c and is a flat list of bytes,
eight per glyph:

    const unsigned char font_cjk8[FONT_GLYPHS][8] = {
        0x00, 0x00, ...   (8 numbers = one glyph)

index = (gb_hi - 0xA1) * 94 + (gb_lo - 0xA1)
"""

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "work", "fxtxt", "src", "font_cjk8.c")
MARK = "font_cjk8[FONT_GLYPHS][8]"


def load():
    text = io.open(FONT, encoding="utf-8", errors="surrogateescape").read()
    body = text.index("{", text.index(MARK)) + 1
    hits = [(m.start(), int(m.group(1), 16))
            for m in re.finditer(r"0[xX]([0-9a-fA-F]{2})", text[body:])]
    table = []
    starts = []
    for i in range(0, len(hits) - 7, 8):
        table.append([v for _, v in hits[i:i + 8]])
        starts.append(body + hits[i][0])
    return table, starts


def art(bits):
    return ["".join("#" if b & (0x80 >> i) else "." for i in range(8)) for b in bits]


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    png = None
    if "--png" in argv:
        png = argv[argv.index("--png") + 1]
        args.remove(png)

    table, starts = load()
    print("font_cjk8: %d glyphs" % len(table))

    picked = []
    for ch in args:
        try:
            hi, lo = ch.encode("gb2312")
        except UnicodeEncodeError:
            print("%s: not in GB2312" % ch)
            continue
        idx = (hi - 0xA1) * 94 + (lo - 0xA1)
        if idx >= len(table):
            print("%s: index %d beyond the table" % (ch, idx))
            continue
        bits = table[idx]
        print()
        print("%s  GB2312 %02X%02X  index %d  byte offset %d"
              % (ch, hi, lo, idx, starts[idx]))
        print("hex  " + ", ".join("0x%02X" % b for b in bits))
        for line in art(bits):
            print("     " + line)
        picked.append((ch, bits))

    if png and picked:
        from PIL import Image
        s = 16
        img = Image.new("L", (len(picked) * 12 * s, 12 * s), 255)
        px = img.load()
        for k, (_, bits) in enumerate(picked):
            for y, b in enumerate(bits):
                for x in range(8):
                    if b & (0x80 >> x):
                        for dy in range(s):
                            for dx in range(s):
                                px[(k * 12 + 2) * s + x * s + dx,
                                   2 * s + y * s + dy] = 0
        img.save(png)
        print()
        print("png: " + png)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv)
