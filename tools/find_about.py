import io
import re

M = "work/fxtxt/src/main.c"
t = io.open(M, encoding="utf-8", errors="surrogateescape").read()
i = t.index("draw_set_about(void)")
seg = t[i:i + 900]
for ln in seg.splitlines():
    if "FXTXT" in ln or "draw_ui" in ln:
        print(repr(ln)[:90])
