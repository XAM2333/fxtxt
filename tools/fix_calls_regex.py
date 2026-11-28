import io

p = "tools/g1a_calls.py"
s = io.open(p, encoding="utf-8").read()
old = [l for l in s.splitlines() if l.startswith("LINE = re.compile")][0]
new = 'LINE = re.compile(r"^\\s*([0-9a-f]+):\\s+([0-9a-f]{2})\\s+([0-9a-f]{2})\\s+(\\S.*)")'
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print(new)
