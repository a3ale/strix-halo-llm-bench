"""Decode speed of a Lemonade model under different MTP draft settings (greedy, fixed prompts).

  python mtp_sweep.py MODEL "--spec-draft-n-max 3" "--spec-draft-n-max 4 --spec-draft-p-min 0.75" ...
Appends one JSON line per (setting, prompt) to results/mtp_sweep.jsonl.
"""
import json, os, sys, time, urllib.request

BASE = "http://127.0.0.1:13305/api/v1"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "mtp_sweep.jsonl")
PROMPTS = {
    "bond": "A 5-year annual-pay bond has a 4% coupon and yields 5%. Compute its price per 100 face and its Macaulay duration. Be concise.",
    "lru": "Write a Python class implementing an LRU cache with O(1) get and put, with docstrings and a short usage example.",
    "essay": "Explain in about 400 words why diversification reduces portfolio risk, with one numeric example.",
}


def http(method, path, body=None, timeout=1800):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode() if body is not None else None,
                                 method=method, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    model, settings = sys.argv[1], sys.argv[2:]
    for s in settings:
        http("POST", "/unload", {})
        t0 = time.perf_counter()
        r = http("POST", "/load", {"model_name": model, "ctx_size": 32768, "llamacpp_args": f"--parallel 1 {s}".strip()})
        load_s = time.perf_counter() - t0
        launch = [m["launch_command"] for m in http("GET", "/health")["all_models_loaded"]]
        for name, prompt in PROMPTS.items():
            d = http("POST", "/chat/completions", {"model": model, "messages": [{"role": "user", "content": prompt}],
                                                   "max_tokens": 8000, "temperature": 0, "seed": 42})
            t = d.get("timings", {})
            rec = {"model": model, "setting": s, "prompt": name, "decode_tps": t.get("predicted_per_second"),
                   "n": t.get("predicted_n"), "draft_n": t.get("draft_n"), "accepted": t.get("draft_n_accepted"),
                   "load_status": r.get("status"), "load_s": round(load_s, 1), "launch": launch}
            with open(OUT, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            print(f"{s or '(default)':45} {name:6} {rec['decode_tps'] and round(rec['decode_tps'], 1)} tok/s "
                  f"n={rec['n']} acc={rec['accepted']}/{rec['draft_n']}", flush=True)
    http("POST", "/unload", {})


if __name__ == "__main__":
    main()
