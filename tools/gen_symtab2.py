import io
import re

src = io.open("work/fxtxt/src/font_cjk8.c", encoding="utf-8", errors="surrogateescape").read()
body = src[src.index("{") + 1: src.rindex("}")]
vals = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", body)]
glyphs = [vals[i * 8:(i + 1) * 8] for i in range(len(vals) // 8)]
blank = [all(v == 0 for v in g) for g in glyphs]

PER = 65
cells = []          # compact list of live GB indices
pages = []          # (first, count, label bytes)


def gb_at(idx):
    return bytes([0xA1 + idx // 94, 0xA1 + idx % 94])


for area in range(1, 10):
    live = [i for i in range((area - 1) * 94, area * 94)
            if i < len(blank) and not blank[i]]
    for k in range(0, len(live), PER):
        chunk = live[k:k + PER]
        lab = b"".join(gb_at(i) for i in chunk[:2])
        pages.append((len(cells), len(chunk), lab))
        cells.extend(chunk)

lines_cells = []
for i in range(0, len(cells), 12):
    lines_cells.append("\t" + ", ".join(str(c) for c in cells[i:i + 12]) + ",")
lines_pages = ['\t{ %d, %d, "%s" },' % (a, b, "".join("\\x%02X" % x for x in l))
               for a, b, l in pages]

io.open(".tmp/symcells.txt", "w", encoding="utf-8").write("\n".join(lines_cells))
io.open(".tmp/sympgs.txt", "w", encoding="utf-8").write("\n".join(lines_pages))
print("cells", len(cells), "pages", len(pages))
