"""Compact grading view for a batch of models.
  python batchview.py --models A,B,C [--q FIN01,FIN02 | --area finance] [--n 120]
Objective questions: key flags (✓/✗) + answer tail. Subjective: head + tail.
Only ungraded answers with final text are shown. Model ids must be exact."""
import json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SUF = ("_" + os.environ["BENCH_TAG"]) if os.environ.get("BENCH_TAG") else ""
args = sys.argv[1:]
def opt(k, d=None):
    return args[args.index(k) + 1] if k in args else d
models = opt("--models").split(",")
n = int(opt("--n", "120"))
qs = {q["id"]: q for q in json.load(open(os.path.join(HERE, f"questions{SUF}.json"), encoding="utf-8"))}
want = opt("--q").split(",") if opt("--q") else [q for q in qs if not opt("--area") or qs[q]["area"] == opt("--area")]
src = open(os.path.join(HERE, "grade_batch.py"), encoding="utf-8").read()
KEYS = eval(src.split("KEYS = ")[1].split("\n}\n")[0] + "\n}")
g = {(x["model"], x["qid"]) for x in map(json.loads, open(os.path.join(HERE, f"grades{SUF}.jsonl"), encoding="utf-8"))}
raw = {}
for l in open(os.path.join(HERE, "results", f"raw{SUF}.jsonl"), encoding="utf-8"):
    r = json.loads(l); raw[(r["model"], r["qid"])] = r
short = {m: f"M{i}" for i, m in enumerate(models)}
print("  ".join(f"{v}={k}" for k, v in short.items()))
for q in want:
    for m in models:
        r = raw.get((m, q))
        if not r or (m, q) in g or not (r.get("answer") or "").strip():
            continue
        a = r["answer"].strip()
        norm = re.sub(r"\\d?frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", a).replace("\\,", "").replace("{,}", ",")
        if qs[q]["type"] == "objective":
            fl = "".join("✓" if re.search(k, norm, re.I | re.S) else "✗" for k in KEYS.get(q, []))
            print(f"{q} {short[m]} {fl:4} :: {a[-n:].replace(chr(10), ' ')}")
        else:
            print(f"{q} {short[m]} [{len(a)}c] :: {a[:n // 2].replace(chr(10), ' ')} … {a[-n:].replace(chr(10), ' ')}")
