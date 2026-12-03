import io
import re

src = io.open("work/fxtxt/src/font_cjk8.c", encoding="utf-8", errors="surrogateescape").read()
body = src[src.index("{") + 1: src.rindex("}")]
vals = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", body)]
glyphs = [vals[i * 8:(i + 1) * 8] for i in range(len(vals) // 8)]
blank = [all(v == 0 for v in g) for g in glyphs]
print("glyphs", len(glyphs))

ROWS, COLS = 5, 13
PER = ROWS * COLS


def gb_at(idx):
    return bytes([0xA1 + idx // 94, 0xA1 + idx % 94])


names = ["", "标点", "序号", "全角", "平假", "片假", "希腊", "俄文", "注音", "制表"]
entries = []
for area in range(1, 10):
    start = (area - 1) * 94
    for part in range((94 + PER - 1) // PER):
        off = part * PER
        n = min(PER, 94 - off)
        picks = []
        for i in range(off, off + n):
            g = start + i
            if g < len(blank) and not blank[g]:
                picks.append(gb_at(g))
            if len(picks) == 2:
                break
        lab = b"".join(picks) if picks else names[area].encode("cp936")
        entries.append((start + off, n, lab))

lines = []
for s, n, lab in entries:
    esc = "".join("\\x%02X" % b for b in lab)
    lines.append('\t{ %d, %d, "%s" },' % (s, n, esc))
print(len(entries), "pages")
io.open(".tmp/symtab.txt", "w", encoding="utf-8").write("\n".join(lines))
print("\n".join(lines[:6]))
