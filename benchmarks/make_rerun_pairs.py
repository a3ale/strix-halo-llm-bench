"""List hard-set answers that hit the output cap -> rerun_pairs.json (for the 32k re-run)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
raw = {}
for l in open(os.path.join(HERE, "results", "raw_hard.jsonl"), encoding="utf-8"):
    r = json.loads(l); raw[(r["model"], r["qid"])] = r
pairs = sorted([m, q] for (m, q), r in raw.items() if r.get("finish_reason") == "length" or r.get("timed_out"))
json.dump(pairs, open(os.path.join(HERE, "rerun_pairs.json"), "w"), indent=0)
print(len(pairs), "pairs across", len({m for m, _ in pairs}), "models")
