import io
import re
import runpy

p = "tools/gen_symtab2.py"
s = io.open(p, encoding="utf-8").read()
s2 = s.replace("PER = 65", "PER = 80")
io.open(".tmp/gen80.py", "w", encoding="utf-8", newline="").write(s2)
runpy.run_path(".tmp/gen80.py")

cells = io.open(".tmp/symcells.txt", encoding="utf-8").read()
pages = io.open(".tmp/sympgs.txt", encoding="utf-8").read()

M = "work/fxtxt/src/main.c"
t = io.open(M, encoding="utf-8", errors="surrogateescape").read()


def repl_block(text, start_mark, open_ch, close_ch, body):
    i = text.index(start_mark)
    a = text.index(open_ch, i)
    b = text.index(close_ch, a)
    return text[:a + 1] + "\n" + body + "\n" + text[b:]


t = repl_block(t, "static unsigned short const sym_cell[", "{", "};", cells)
t = repl_block(t, "static sym_pg_t const sym_pg[", "{", "};", pages)

t = t.replace("#define SYM_ROWS 5\t\t/* 13 x 5 cells fill the content area */",
              "#define SYM_ROWS 5\t\t/* 16 x 5 cells fill the content area */")
t = t.replace("#define SYM_PER 65\t\t/* 13 columns x 5 rows, one screen */",
              "#define SYM_PER 80\t\t/* 16 columns x 5 rows, one screen */")
io.open(M, "w", encoding="utf-8", errors="surrogateescape", newline="").write(t)
print("symbol table regenerated for 16 columns")
