import io

p = "tools/patch_bug3a.py"
s = io.open(p, encoding="utf-8").read()

old = '''sub("""		case A_MARK:
			sel_mark();
			break;
		case A_PASTE:
			sel_paste();
			break;""",
    """		case A_MARK:
			sel_begin();
			break;
		case A_PASTE:
			sel_paste();
			break;
		case A_COPY:
			sel_copy(0);
			break;
		case A_CUT:
			sel_copy(1);
			break;
		case A_SEL_EXIT:
			sel_exit();
			break;""")'''

new = '''sub("""		case A_MARK:
			sel_mark();
			return;
		case A_PASTE:
			sel_paste();
			return;""",
    """		case A_MARK:
			sel_begin();
			return;
		case A_PASTE:
			sel_paste();
			return;
		case A_COPY:
			sel_copy(0);
			return;
		case A_CUT:
			sel_copy(1);
			return;
		case A_SEL_EXIT:
			sel_exit();
			return;""")'''

assert old in s
io.open(p, "w", encoding="utf-8", newline="").write(s.replace(old, new))
print("handler anchor fixed")
