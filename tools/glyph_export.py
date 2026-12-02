"""Export single-glyph worksheets for the 8x8 Chinese table.

    python tools\\glyph_export.py 梁 粱 --out out\\glyphs

For every character it writes two files into the output directory:

    <pinyin-ish name>.txt   hex bytes, 8-line ASCII art, GB2312 code, byte offset
    <pinyin-ish name>.png   the same 8x8 bitmap magnified 16x for reading

The bitmap itself is never rescaled: the table stores eight bytes per glyph,
one byte per pixel row, MSB = leftmost pixel.  Use tools\\glyph_set.py to put a
redrawn glyph back into work\\fxtxt\\src\\font_cjk8.c.
"""

import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glyph_dump                                    # noqa: E402


NAMES = {
    "梁": "liang_C1BA",
    "粱": "liang_C1BB",
}


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    out = "out\\glyphs"
    if "--out" in argv:
        out = argv[argv.index("--out") + 1]
        args.remove(out)
    os.makedirs(out, exist_ok=True)

    table, starts = glyph_dump.load()
    for ch in args:
        hi, lo = ch.encode("gb2312")
        idx = (hi - 0xA1) * 94 + (lo - 0xA1)
        bits = table[idx]
        name = NAMES.get(ch, "glyph_%02X%02X" % (hi, lo))

        label = bytes([hi, lo]).decode("gb2312")
        lines = [
            "%s   GB2312 %02X%02X   index %d   byte offset %d" % (label, hi, lo, idx, starts[idx]),
            "",
            "hex   " + ", ".join("0x%02X" % b for b in bits),
            "",
            "        (row 0 is the top pixel row, MSB is the leftmost pixel)",
        ]
        for i, line in enumerate(glyph_dump.art(bits)):
            lines.append("row %d   %s" % (i, line))
        lines += [
            "",
            "write it back with:",
            "    python tools\\glyph_set.py %s %s" % (ch, " ".join("%02X" % b for b in bits)),
        ]
        text_path = os.path.join(out, name + ".txt")
        io.open(text_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

        from PIL import Image
        s = 16
        img = Image.new("L", (12 * s, 12 * s), 255)
        px = img.load()
        for y, b in enumerate(bits):
            for x in range(8):
                if b & (0x80 >> x):
                    for dy in range(s):
                        for dx in range(s):
                            px[(2 + x) * s + dx, (2 + y) * s + dy] = 0
        png_path = os.path.join(out, name + ".png")
        img.save(png_path)
        print("%s -> %s, %s" % (ch, text_path, png_path))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv)
