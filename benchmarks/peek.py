"""Peek into answers:  python peek.py QID MODEL_PREFIX [REGEX | --head N | --range A:B]
REGEX mode prints up to 6 matches (with 60 chars of context) from the final answer."""
import json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
TAG = os.environ.get("BENCH_TAG", "")
SUF = f"_{TAG}" if TAG else ""
qid, mp, *rest = sys.argv[1:]
rows = {}
for l in open(os.path.join(HERE, "results", f"raw{SUF}.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    if r["qid"] == qid and r["model"].startswith(mp):
        rows[r["model"]] = r
for m, r in rows.items():
    a = r.get("answer") or ""
    print(f"## {m} ({len(a)} chars, {r.get('finish_reason')})")
    if not rest or rest[0] == "--head":
        n = int(rest[1]) if rest else 600
        print(a[:n])
    elif rest[0] == "--range":
        s, e = map(int, rest[1].split(":"))
        print(a[s:e])
    else:
        for mt in list(re.finditer(rest[0], a, re.I))[:6]:
            print("  …" + a[max(0, mt.start() - 60): mt.end() + 60].replace("\n", " ") + "…")
