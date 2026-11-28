import io

p = "tools/g1a_syscall_nums.py"
s = io.open(p, encoding="utf-8").read()

s = s.replace(
    'MOVL = re.compile(r"mov\\.l\\s+([0-9a-f]+),r(\\d+)")',
    'MOVL = re.compile(r"mov\\.l\\s+0x[0-9a-f]+,r(\\d+)\\s+!\\s+([0-9a-f]+)")')

s = s.replace('''        ml = MOVL.match(s)
        if ml:
            fa = int(ml.group(1), 16) - BASE
            if 0 <= fa + 4 <= len(data):
                lit[int(ml.group(2))] = int.from_bytes(data[fa:fa + 4], "big")
        ins.append((a, s))''', '''        ml = MOVL.match(s)
        if ml:
            lit[int(ml.group(1))] = int(ml.group(2), 16)
        ins.append((a, s))''')

s = s.replace('''            ml = MOVL.match(t)
            if ml and int(ml.group(2)) == 0:
                fa = int(ml.group(1), 16) - BASE
                if 0 <= fa + 4 <= len(data):
                    fn = int.from_bytes(data[fa:fa + 4], "big")
                break''', '''            ml = MOVL.match(t)
            if ml and int(ml.group(1)) == 0:
                fn = int(ml.group(2), 16)
                break''')

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
