import io
import sys

sys.stdout.reconfigure(encoding="utf-8")
lines = io.open("work/fxtxt/src/main.c", encoding="utf-8",
                errors="surrogateescape").read().split("\n")


def dump(a, b):
    print("--- lines %d..%d" % (a, b))
    for i in range(a - 1, min(b, len(lines))):
        print("%5d %s" % (i + 1, lines[i]))


dump(3960, 4020)     # sel_mark / sel_paste
dump(2170, 2230)     # draw_name
dump(5890, 5930)     # A_PAGE / A_MARK / A_PASTE
