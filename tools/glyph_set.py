"""Write an 8x8 glyph back into work/fxtxt/src/font_cjk8.c.

    python tools\\glyph_set.py 梁 BC,14,96,2C,FE,38,D6,0C
    python tools\\glyph_set.py 粱 --from 梁      # copy another glyph's bytes

Bytes may be given as hex pairs separated by commas or spaces; the tool prints
the new dot matrix so you can check it without opening the file.
"""

import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glyph_dump import FONT, MARK, art, load  # noqa: E402


def patched_bytes(ch, raw):
    hi, lo = ch.encode("gb2312")
    idx = (hi - 0xA1) * 94 + (lo - 0xA1)
    parts = [p for p in re.split(r"[,\s]+", raw.strip()) if p]
    if len(parts) != 8:
        raise SystemExit("need eight bytes, got %d" % len(parts))
    vals = [int(p, 16) for p in parts]
    if any(v < 0 or v > 255 for v in vals):
        raise SystemExit("each byte must be 0x00..0xFF")

    text = io.open(FONT, encoding="utf-8", errors="surrogateescape").read()
    body = text.index("{", text.index(MARK)) + 1
    hits = [m for m in re.finditer(r"0[xX][0-9a-fA-F]{2}", text[body:])]
    first = body + hits[idx * 8].start()
    last = body + hits[idx * 8 + 7].end()
    if text[first:last].count("\n") > 0:
        raise SystemExit("unexpected layout around glyph %d" % idx)

    # keep the file's own line breaking: eight numbers, one per line
    new = ",\n\t".join("0x%02X" % v for v in vals)
    out = text[:first] + new + text[last:]
    io.open(FONT, "w", encoding="utf-8", errors="surrogateescape",
            newline="").write(out)
    print("%s -> glyph %d written" % (ch, idx))
    for line in art(vals):
        print("     " + line)


def main(argv):
    if len(argv) < 3:
        raise SystemExit(__doc__)
    ch = argv[1]
    if argv[2] == "--from":
        table, _ = load()
        src = argv[3]
        hi, lo = src.encode("gb2312")
        raw = ",".join("%02X" % b for b in table[(hi - 0xA1) * 94 + (lo - 0xA1)])
    else:
        raw = " ".join(argv[2:])
    patched_bytes(ch, raw)


if __name__ == "__main__":
    main(sys.argv)
