"""Build a self-contained HTML results page from the benchmark outputs.

  python build_site.py

Writes site/index.html (standalone, for self-hosting) and site/artifact.html (same page without the
document skeleton, for publishing as an Artifact). Reads results/summary*.csv, results/truncation*.json
and the uncensored / Qwen3.8 re-run tables from REPORT.md (run report.py first).
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OUT = os.path.join(HERE, "site")


def num(v):
    if v in (None, "", "None"):
        return None
    if v in ("True", "False"):
        return v == "True"
    try:
        f = float(v)
        return int(f) if f.is_integer() and "." not in v else f
    except ValueError:
        return v


def read_csv(name):
    p = os.path.join(RES, name)
    if not os.path.exists(p):
        return []
    return [{k: num(v) for k, v in r.items()} for r in csv.DictReader(open(p, encoding="utf-8"))]


def md_table(section):
    """Rows of the first markdown table under a '## section' heading in REPORT.md."""
    txt = open(os.path.join(HERE, "REPORT.md"), encoding="utf-8").read()
    i = txt.find("## " + section)
    if i < 0:
        return []
    rows = []
    for ln in txt[i:].splitlines()[1:]:
        if ln.startswith("## "):
            break
        if ln.startswith("|") and not ln.startswith("|---"):
            rows.append([c.strip().replace("**", "") for c in ln.strip("|").split("|")])
    return rows


def main():
    main_rows = read_csv("summary.csv")
    hard = {r["model"]: r for r in read_csv("summary_hard.csv")}
    for r in read_csv("summary_rerun32.csv"):
        if r["model"] in hard:
            hard[r["model"]].update({"rerun": r["rerun"], "rerun_fixed": r["fixed"],
                                     "cl32": r["new_cl"], "fi32": r["new_fi"]})
    for h in hard.values():
        h.setdefault("rerun", 0); h.setdefault("rerun_fixed", 0)
        h.setdefault("cl32", h["hard_code_logic"]); h.setdefault("fi32", h["fixed_income"])

    trunc = {}
    for tag, key in [("", "main"), ("_hard", "hard"), ("_rerun32", "rerun")]:
        p = os.path.join(RES, f"truncation{tag}.json")
        if os.path.exists(p):
            for v in json.load(open(p, encoding="utf-8")).values():
                d = trunc.setdefault(v["model"], {})
                d[f"{key}_{v['label']}"] = d.get(f"{key}_{v['label']}", 0) + 1
    trunc_rows = [{"model": m, **d} for m, d in trunc.items()]

    unc = md_table("Uncensored / abliterated vs base model")
    unc_rows = []
    if unc:
        hdr = unc[0]
        for r in unc[1:]:
            d = dict(zip(hdr, r))
            base, _, var = d["Base → Uncensored"].partition(" → ")
            unc_rows.append({"base": base, "variant": var, "intel_base": num(d["Intel base"]), "intel_unc": num(d["Intel unc"]),
                             "d_intel": num(d["Δ Intel"]), "d_fin": num(d["Δ Fin"]), "d_prog": num(d["Δ Prog"]),
                             "d_math": num(d["Δ Math"]), "d_logic": num(d["Δ Logic"]), "d_mkt": num(d["Δ Mkt"]),
                             "d_plan": num(d["Δ Plan"]), "d_know": num(d["Δ Know"]), "d_trunc": num(d["Δ Trunc %"]),
                             "d_codeh": num(d["Δ Code-H"].replace("–", "")), "d_logich": num(d["Δ Logic-H"].replace("–", "")),
                             "d_fi": num(d["Δ FixInc"].replace("–", "")), "changed": num(d["Changed answers"])})
    # add post-rerun hard comparison for each pair
    for u in unc_rows:
        b, v = hard.get(u["base"]), hard.get(u["variant"])
        u["cl32_base"], u["cl32_unc"] = (b or {}).get("cl32"), (v or {}).get("cl32")
        u["fi32_base"], u["fi32_unc"] = (b or {}).get("fi32"), (v or {}).get("fi32")

    q38 = md_table("Re-run: main-set cut-offs at 32k")
    q38_rows = [{"model": r[0], "rerun": num(r[1].replace("–", "")), "intel8": num(r[2]), "intel32": num(r[3]),
                 "cl8": num(r[4]), "cl32": num(r[5])} for r in q38[1:]]

    data = {"main": main_rows, "hard": list(hard.values()), "trunc": trunc_rows,
            "unc": unc_rows, "q38": q38_rows}
    n_ok = sum(1 for r in main_rows if r.get("intelligence") is not None)
    n_graded = (sum(r.get("graded") or 0 for r in main_rows) + sum(h.get("graded") or 0 for h in hard.values()))
    stats = {"models": n_ok, "failed": sum(1 for r in main_rows if r.get("intelligence") is None),
             "graded": n_graded + sum(1 for f in ("grades_rerun32.jsonl", "grades_rerun32main.jsonl") for l in open(os.path.join(HERE, f), encoding="utf-8") if l.strip()), "hard_models": len(hard)}

    tpl = open(os.path.join(HERE, "site_template.html"), encoding="utf-8").read()
    body = (tpl.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
               .replace("__N_MODELS__", str(stats["models"])).replace("__N_FAILED__", str(stats["failed"]))
               .replace("__N_GRADED__", f"{stats['graded']:,}").replace("__N_HARD__", str(stats["hard_models"])))
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "artifact.html"), "w", encoding="utf-8").write(body)
    head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<style>html{color-scheme:light dark}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
            '</head>\n<body>\n')
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(head + body + "\n</body>\n</html>\n")
    print(f"wrote site/index.html and site/artifact.html ({len(body) // 1024} KB, {stats})")


if __name__ == "__main__":
    main()
