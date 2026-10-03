"""Append grades. Input lines on stdin:  QID | model-prefix | score | note
Model prefix must match exactly one benchmarked model (exact id wins).

  python add_grades.py < grades.txt
  python add_grades.py --force < fix.txt   # override existing grades (latest wins)
  python add_grades.py --auto-trunc    # score 5 for every ungraded answer with no final answer
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = os.environ.get("BENCH_TAG", "")
SUF = f"_{TAG}" if TAG else ""
RAW = os.path.join(HERE, "results", f"raw{SUF}.jsonl")
GRADES = os.path.join(HERE, f"grades{SUF}.jsonl")


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    raw = {}
    for r in load(RAW):
        raw[(r["model"], r["qid"])] = r
    have = {(g["model"], g["qid"]) for g in load(GRADES)}
    models = sorted({m for m, _ in raw})
    out = []
    if "--auto-trunc" in sys.argv:
        for (m, q), r in sorted(raw.items()):
            if (m, q) not in have and not (r.get("answer") or "").strip():
                why = "timeout" if r.get("timed_out") else ("error" if r.get("error") else "truncated at token cap")
                out.append({"model": m, "qid": q, "score": 5, "note": f"no final answer ({why})", "auto": True})
    else:
        for line in sys.stdin:
            if not line.strip() or line.startswith("#"):
                continue
            q, mp, s, *note = [x.strip() for x in line.split("|")]
            cands = [m for m in models if m == mp] or [m for m in models if m.startswith(mp)]
            if len(cands) != 1:
                print(f"!! {q} '{mp}' matches {cands}")
                continue
            m = cands[0]
            if (m, q) not in raw:
                print(f"!! no result for {m} {q}")
                continue
            if (m, q) in have and "--force" not in sys.argv:
                print(f"-- already graded {m} {q}, skipping (use --force to override)")
                continue
            score, nt = int(s), note[0] if note else ""
            if raw[(m, q)].get("finish_reason") == "length" and score > 20:
                print(f"~~ {q} {m}: truncated at token cap -> clamped {score} to 20")
                score, nt = 20, nt + f" [clamped from {s}: truncated]"
            out.append({"model": m, "qid": q, "score": score, "note": nt})
            have.add((m, q))
    with open(GRADES, "a", encoding="utf-8") as f:
        for g in out:
            f.write(json.dumps(g, ensure_ascii=False) + "\n")
    print(f"added {len(out)} grades")


if __name__ == "__main__":
    main()
