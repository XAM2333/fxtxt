import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = io.open("work/fxtxt/src/main.c", encoding="utf-8", errors="surrogateescape").read()


def show(pat, n=4, width=120):
    print("=== %s" % pat)
    for m in list(re.finditer(pat, t))[:n]:
        ln = t.count("\n", 0, m.start()) + 1
        print("%5d %s" % (ln, t[m.start():m.start() + width].split("\n")[0]))


show(r"static void sel_mark\(void\)")
show(r"static void sel_paste\(void\)")
show(r"case A_MARK:")
show(r"case A_PASTE:")
show(r"static int sel_anchor")
show(r"static void draw_name\(void\)")
show(r"draw_ui\(2, CONTENT_Y \+ 32")
show(r"case A_PAGE:")
show(r"if \(next_icon")
