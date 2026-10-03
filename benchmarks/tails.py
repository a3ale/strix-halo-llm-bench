"""Compact view of ungraded answers: one line per answer with its final N chars.
  python tails.py QID [QID ...] [--n 120]      e.g. python tails.py LOG01 LOG02
Answers with no final text are skipped (use add_grades.py --auto-trunc for those)."""
import json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
TAG = os.environ.get("BENCH_TAG", "")
SUF = f"_{TAG}" if TAG else ""
args = sys.argv[1:]
n = 120
if "--n" in args:
    i = args.index("--n"); n = int(args[i + 1]); del args[i:i + 2]
graded = {(g["model"], g["qid"]) for g in map(json.loads, open(os.path.join(HERE, f"grades{SUF}.jsonl"), encoding="utf-8"))}
rows = {}
for l in open(os.path.join(HERE, "results", f"raw{SUF}.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    rows[(r["model"], r["qid"])] = r
for q in args:
    for (m, qq), r in sorted(rows.items()):
        a = (r.get("answer") or "").strip()
        if qq == q and (m, q) not in graded and a:
            flag = "" if r.get("finish_reason") == "stop" else f" [{r.get('finish_reason')}]"
            print(f"{q} {m[:26]}{flag} :: {a[-n:].replace(chr(10), ' ')}")
