import io

p = "tools/patch_imevol.py"
s = io.open(p, encoding="utf-8").read()
s = s.replace('t.index("static void ime_load(char *name)")',
              't.index("static void ime_load(void)")')
s = s.replace("load_body = '''static void ime_load(char *name)",
              "load_body = '''static void ime_load(void)")
io.open(p, "w", encoding="utf-8", newline="").write(s)
print("marker fixed")
