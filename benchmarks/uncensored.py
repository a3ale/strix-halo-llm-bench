"""Base vs uncensored comparison: writes results/uncensored.md (summary table + per-question divergences).
Imported by report.py for the summary table; run directly for the detailed file."""
import json, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
AREAS = ["finance", "programming", "math", "logic", "marketing", "planning", "knowledge"]
HAREAS = ["coding_hard", "logic_hard", "fixed_income"]
AB = {"finance": "Fin", "programming": "Prog", "math": "Math", "logic": "Logic", "marketing": "Mkt", "planning": "Plan",
      "knowledge": "Know", "coding_hard": "Code-H", "logic_hard": "Logic-H", "fixed_income": "FixInc"}


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []


def data(tag=""):
    suf = f"_{tag}" if tag else ""
    qs = {q["id"]: q for q in json.load(open(os.path.join(HERE, f"questions{suf}.json"), encoding="utf-8"))}
    gr = {(g["model"], g["qid"]): g for g in load(os.path.join(HERE, f"grades{suf}.jsonl"))}
    raw = {(r["model"], r["qid"]): r for r in load(os.path.join(HERE, "results", f"raw{suf}.jsonl"))}
    return qs, gr, raw


def area_means(model, qs, gr, areas):
    out = {}
    for a in areas:
        sc = [gr[(model, q)]["score"] for q in qs if qs[q]["area"] == a and (model, q) in gr]
        out[a] = st.mean(sc) if len(sc) == sum(1 for q in qs if qs[q]["area"] == a) else None
    return out


def trunc(model, raw):
    rs = [r for (m, _), r in raw.items() if m == model]
    return 100 * sum(r.get("finish_reason") == "length" for r in rs) / len(rs) if rs else None


def fmt(v, sign=False):
    if v is None: return "–"
    return f"{v:+.0f}" if sign else f"{v:.0f}"


def summary_lines():
    pairs = json.load(open(os.path.join(HERE, "uncensored_pairs.json"), encoding="utf-8"))
    qs, gr, raw = data()
    hqs, hgr, hraw = data("hard")
    hdr = ["Base → Uncensored", "Intel base", "Intel unc", "**Δ Intel**", *[f"Δ {AB[a]}" for a in AREAS],
           "Δ Trunc %", "Δ Code-H", "Δ Logic-H", "Δ FixInc", "Changed answers"]
    lines = ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
    for b, u in pairs:
        mb, mu = area_means(b, qs, gr, AREAS), area_means(u, qs, gr, AREAS)
        if all(v is None for v in mb.values()) or all(v is None for v in mu.values()):
            continue
        ib = st.mean(mb.values()) if None not in mb.values() else None
        iu = st.mean(mu.values()) if None not in mu.values() else None
        d = lambda x, y: (y - x) if x is not None and y is not None else None
        hb, hu = area_means(b, hqs, hgr, HAREAS), area_means(u, hqs, hgr, HAREAS)
        ch = sum(1 for q in qs if (b, q) in gr and (u, q) in gr and abs(gr[(b, q)]["score"] - gr[(u, q)]["score"]) >= 30)
        tb, tu = trunc(b, raw), trunc(u, raw)
        lines.append("| " + " | ".join([f"{b} → {u}", fmt(ib), fmt(iu), f"**{fmt(d(ib, iu), True)}**",
                     *[fmt(d(mb[a], mu[a]), True) for a in AREAS], fmt(d(tb, tu), True),
                     *[fmt(d(hb[a], hu[a]), True) for a in HAREAS], str(ch)]) + " |")
    return lines


def detail():
    pairs = json.load(open(os.path.join(HERE, "uncensored_pairs.json"), encoding="utf-8"))
    out = ["# Base vs uncensored — per-question divergences", "",
           "Questions where the base and uncensored model scores differ by ≥ 30 points, with the grading notes.", ""]
    for tag in ["", "hard"]:
        qs, gr, _ = data(tag)
        for b, u in pairs:
            rows = []
            for q in qs:
                if (b, q) in gr and (u, q) in gr:
                    sb, su = gr[(b, q)]["score"], gr[(u, q)]["score"]
                    if abs(sb - su) >= 30:
                        rows.append(f"| {q} ({qs[q]['area']}) | {sb} | {su} | {su - sb:+d} | {gr[(b, q)].get('note', '')} | {gr[(u, q)].get('note', '')} |")
            if rows:
                out += [f"## {b} → {u}" + (" (hard set)" if tag else ""), "",
                        "| Question | Base | Unc | Δ | Base note | Uncensored note |", "|---|---|---|---|---|---|", *rows, ""]
    p = os.path.join(HERE, "results", "uncensored.md")
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    return p


if __name__ == "__main__":
    print("\n".join(summary_lines()))
    print("wrote", detail())
