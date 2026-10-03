"""Record grades using M-index aliases from a batch file.  stdin lines: QID Mi SCORE note   (batch file: first arg)"""
import sys, subprocess
models = open(sys.argv[1], encoding="utf-8").read().strip().split(",")
out = []
for line in sys.stdin:
    if not line.strip(): continue
    q, mi, s, *n = line.strip().split(" ", 3)
    out.append(f"{q}|{models[int(mi[1:])]}|{s}|{n[0] if n else ''}")
import os
p = subprocess.run([sys.executable, "add_grades.py"], env=os.environ, input="\n".join(out), capture_output=True, text=True, encoding="utf-8")
print(p.stdout.strip()[-400:])
