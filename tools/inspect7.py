import io
import sys

sys.stdout.reconfigure(encoding="utf-8")
lines = io.open("work/fxtxt/src/main.c", encoding="utf-8",
                errors="surrogateescape").read().split("\n")
for i in range(5900, 5935):
    print("%5d %s" % (i + 1, lines[i]))
