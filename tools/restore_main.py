import io
import subprocess

M = "work/fxtxt/src/main.c"
raw = subprocess.run(["git", "show", "HEAD:work/fxtxt/src/main.c"],
                     capture_output=True).stdout
io.open(M, "wb").write(raw)
print("restored %d bytes from HEAD" % len(raw))
