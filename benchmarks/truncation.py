"""Classify answers that hit the output-token cap:
  loop     - degenerate verbatim repetition (same lines/phrases over and over)
  cycling  - re-derives / second-guesses the same thing repeatedly ("wait", "let me recheck") with low novelty
  budget   - still making new progress when cut off (genuinely needed more tokens)

  python truncation.py [--tag hard] [--show loop|cycling|budget] [--model PREFIX]
Writes results/truncation{_tag}.json (per-row labels + metrics) used by report.py.
"""
import json, os, re, sys, zlib
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding="utf-8")

FINALIZE = re.compile(r"(I'll (write|make sure|start|use|now|format|output|present)|the response is ready|ready to (write|answer|output)|final answer[:\s]|^\s*okay\.?\s*$|let me (write|draft|finalize)|i am ready|writing the (final )?(response|answer))", re.I | re.M)
RESTART = re.compile(r"\b(wait|actually|hmm|let me (re|double|check|verify|try|recompute|redo)|re-?(check|calculate|compute|examine|evaluate)|hold on|no,|that's not right|mistake|I made an error|recount|again)\b", re.I)


def metrics(text, answer=""):
    tail = text[-12000:]
    near = text[-4000:]
    b = tail.encode("utf-8", "ignore")
    comp = len(zlib.compress(b, 9)) / max(1, len(b))
    lines = [l.strip() for l in re.split(r"[\n\.!?]", tail) if len(l.strip()) > 25]
    lc = Counter(lines)
    rep_lines = sum(c for l, c in lc.items() if c >= 3) / max(1, len(lines))
    words = re.findall(r"\w+", tail.lower())
    grams = [" ".join(words[i:i + 8]) for i in range(max(0, len(words) - 8))]
    distinct8 = len(set(grams)) / max(1, len(grams))
    restarts = len(RESTART.findall(tail)) / max(1, len(words)) * 1000
    nw = re.findall(r"\w+", near)
    restarts_near = len(RESTART.findall(near)) / max(1, len(nw)) * 1000
    # answer restarted: the opening of the final answer appears several times
    head = re.sub(r"\s+", " ", answer.strip())[:50]
    answer_restarts = re.sub(r"\s+", " ", text).count(head) if len(head) >= 30 else 0
    finalize_near = len(FINALIZE.findall(near))
    longest_run = max((len(m.group(0)) for m in re.finditer(r"(.)\1{49,}", text[-20000:])), default=0)
    # novelty: share of numbers/equations in the last third not seen in the first two thirds
    nums = re.findall(r"\d+(?:\.\d+)?", text)
    k = len(nums) * 2 // 3
    novel = (len(set(nums[k:]) - set(nums[:k])) / max(1, len(set(nums[k:])))) if len(set(nums[k:])) >= 10 else None
    return {"compress": round(comp, 3), "rep_lines": round(rep_lines, 3), "distinct8": round(distinct8, 3),
            "restarts_per_1k": round(restarts, 1), "restarts_near": round(restarts_near, 1),
            "in_answer": len(answer.strip()) > 300, "finalize_near": finalize_near, "char_run": longest_run, "answer_restarts": answer_restarts, "novel_nums": None if novel is None else round(novel, 2)}


def classify(m):
    if m["rep_lines"] >= 0.25 or m["distinct8"] <= 0.55 or m["compress"] <= 0.10 or m["char_run"] >= 200:
        return "loop"
    if m["finalize_near"] >= 5:
        return "cycling"   # stuck announcing/finalizing the answer without producing it
    if m["answer_restarts"] >= 3:
        return "cycling"
    if m["in_answer"] and m["restarts_near"] < 4:
        return "budget"
    if m["restarts_near"] >= 6 or m["restarts_per_1k"] >= 8 or (m["distinct8"] <= 0.80 and m["restarts_per_1k"] >= 3) or \
       (m["novel_nums"] is not None and m["novel_nums"] <= 0.15 and m["restarts_per_1k"] >= 3):
        return "cycling"
    return "budget"


def main():
    args = sys.argv[1:]
    tag = args[args.index("--tag") + 1] if "--tag" in args else ""
    show = args[args.index("--show") + 1] if "--show" in args else None
    mp = args[args.index("--model") + 1] if "--model" in args else ""
    suf = f"_{tag}" if tag else ""
    rows = {}
    for l in open(os.path.join(HERE, "results", f"raw{suf}.jsonl"), encoding="utf-8"):
        r = json.loads(l); rows[(r["model"], r["qid"])] = r
    out = {}
    for (m, q), r in sorted(rows.items()):
        if r.get("finish_reason") != "length":
            continue
        text = (r.get("reasoning") or "") + "\n" + (r.get("answer") or "")
        mt = metrics(text, r.get("answer") or ""); lab = classify(mt)
        out[f"{m}|{q}"] = {"model": m, "qid": q, "label": lab, **mt}
        if (show is None or show == lab) and m.startswith(mp):
            print(f"{lab:8} {m[:34]:34} {q}  {mt}")
            if show:
                print("     …" + text[-350:].replace("\n", " ") + "\n")
    json.dump(out, open(os.path.join(HERE, "results", f"truncation{suf}.json"), "w", encoding="utf-8"), indent=1)
    c = Counter(v["label"] for v in out.values())
    print(f"\n{len(out)} truncated answers: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))


if __name__ == "__main__":
    main()
