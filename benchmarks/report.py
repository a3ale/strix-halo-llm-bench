"""Merge perf + grades into results/summary.csv and REPORT.md. Works on partial data."""
import csv, json, math, os, statistics as st
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
AREAS = ["finance", "programming", "math", "logic", "marketing", "planning", "knowledge"]
W_INTEL, W_PERF = 0.7, 0.3
PRACTICAL_AREAS = ["programming", "logic"]
W_EFF_Q, W_EFF_T, W_EFF_K = 0.6, 0.25, 0.15


def load(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def lognorm(v, lo, hi, invert=False):
    """Map v to 0..100 on a log scale between lo and hi (clipped)."""
    if v is None or lo is None or hi is None or v <= 0 or hi <= lo:
        return None
    x = (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
    x = min(1, max(0, x))
    return 100 * (1 - x if invert else x)


def main():
    qs = json.load(open(os.path.join(HERE, "questions.json"), encoding="utf-8"))
    n_q = len(qs)
    raw = {}
    for r in load(os.path.join(RES, "raw.jsonl")):
        raw[(r["model"], r["qid"])] = r
    grades = {(g["model"], g["qid"]): g["score"] for g in load(os.path.join(HERE, "grades.jsonl"))}
    perf = {}
    for p in load(os.path.join(RES, "models_perf.jsonl")):
        perf.setdefault(p["model"], p)  # first load record = cold load

    models = sorted({m for m, _ in raw} | set(perf), key=lambda m: perf.get(m, {}).get("size_gb") or 0)
    rows = []
    for m in models:
        p = perf.get(m, {})
        rs = [r for (mm, _), r in raw.items() if mm == m and not r.get("error")]
        row = {"model": m, "size_gb": p.get("size_gb"),
               "load_ok": p.get("load_ok"), "load_s": p.get("load_time_s") if p.get("load_ok") else None,
               "answered": len(rs), "graded": sum(1 for (mm, _) in grades if mm == m),
               "ttft_s": med(r.get("client_ttft_s") for r in rs),
               "ttfa_s": med(r.get("client_ttfa_s") for r in rs),
               "resp_s": med(r.get("total_s") for r in rs),
               "tps": med(r.get("server_decode_tps") for r in rs),
               "avg_tokens": round(st.mean(r.get("completion_tokens") or 0 for r in rs)) if rs else None,
               "truncated_pct": round(100 * sum(r.get("finish_reason") == "length" for r in rs) / len(rs)) if rs else None}
        for a in AREAS:
            sc = [grades[(m, q["id"])] for q in qs if q["area"] == a and (m, q["id"]) in grades]
            row[a] = round(st.mean(sc), 1) if sc else None
        area_vals = [row[a] for a in AREAS if row[a] is not None]
        row["intelligence"] = round(st.mean(area_vals), 1) if len(area_vals) == len(AREAS) else None
        # Practical (coding + reasoning) score, excluding general knowledge / business writing
        prac = [row[a] for a in PRACTICAL_AREAS]
        row["code_logic"] = round(st.mean(prac), 1) if all(v is not None for v in prac) else None
        # Efficiency: real time + response size per unit of quality
        gr = [r for r in rs if (m, r["qid"]) in grades and r.get("total_s")]
        row["med_tokens"] = med(r.get("completion_tokens") for r in rs)
        row["mean_s"] = round(st.mean(r["total_s"] for r in gr), 1) if gr else None
        row["useful_per_hour"] = (round(3600 * sum(grades[(m, r["qid"])] / 100 for r in gr) / sum(r["total_s"] for r in gr), 1)
                                  if gr else None)
        row["pts_per_1k_tokens"] = (round(sum(grades[(m, r["qid"])] for r in gr) / max(1, sum(r.get("completion_tokens") or 0 for r in gr)) * 1000, 1)
                                    if gr else None)
        rows.append(row)

    # Fixed log-scale anchors so the index is stable as models are added:
    # decode 5..150 tok/s, TTFT 0.05..10 s, cold load 1..180 s.
    for r in rows:
        parts = [(lognorm(r["tps"], 5, 150), 0.5),
                 (lognorm(r["ttft_s"], 0.05, 10, invert=True), 0.25),
                 (lognorm(r["load_s"], 1, 180, invert=True), 0.25)]
        parts = [(v, w) for v, w in parts if v is not None]
        r["perf_index"] = round(sum(v * w for v, w in parts) / sum(w for _, w in parts), 1) if parts else None
    # Efficiency index: 60% quality, 25% real time per answer (median, log 5 s -> 300 s), 15% response size (median tokens, log 150 -> 6000)
    for r in rows:
        ts = lognorm(r["resp_s"], 5, 300, invert=True); ks = lognorm(r["med_tokens"], 150, 6000, invert=True)
        r["efficiency"] = (round(W_EFF_Q * r["intelligence"] + W_EFF_T * ts + W_EFF_K * ks, 1)
                           if r.get("intelligence") is not None and ts is not None and ks is not None else None)
    for r in rows:
        r.setdefault("perf_index", None)
        r["summary"] = (round(W_INTEL * r["intelligence"] + W_PERF * r["perf_index"], 1)
                        if r["intelligence"] is not None and r["perf_index"] is not None else None)
        r["practical"] = (round(W_INTEL * r["code_logic"] + W_PERF * r["perf_index"], 1)
                          if r["code_logic"] is not None and r["perf_index"] is not None else None)

    rows.sort(key=lambda r: (r["summary"] is None, -(r["summary"] or 0), -(r["intelligence"] or 0)))
    cols = ["model", "size_gb", "load_s", "ttft_s", "ttfa_s", "resp_s", "tps", "avg_tokens", "truncated_pct",
            *AREAS, "intelligence", "code_logic", "perf_index", "summary", "practical",
            "med_tokens", "mean_s", "useful_per_hour", "pts_per_1k_tokens", "efficiency", "answered", "graded", "load_ok"]
    with open(os.path.join(RES, "summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows({c: r.get(c) for c in cols} for r in rows)

    def fmt(v, nd=1):
        if v is None:
            return "–"
        return f"{v:.{nd}f}" if isinstance(v, float) else str(v)

    hdr = ["#", "Model", "GB", "Load s", "TTFT s", "Answer s", "tok/s", "Avg tok", "Trunc %",
           "Fin", "Prog", "Math", "Logic", "Mkt", "Plan", "Know", "**Intel**", "**Code+Logic**", "**Perf**", "**Summary**"]
    lines = [f"# Local LLM Benchmark — Lemonade server\n",
             f"_Generated {datetime.now():%Y-%m-%d %H:%M}. {len(rows)} models; {n_q} questions × 7 areas; "
             f"temperature 0, max 8192 output tokens, ctx 16384. Scores 1–100 graded by Claude._\n",
             "**Columns:** Load s = cold load wall time · TTFT = median time to first token (incl. reasoning) · "
             "Answer s = median time until the first *final-answer* token (reasoning models think first) · "
             "tok/s = median server decode speed · Trunc % = answers cut off at 8192 tokens · "
             f"Perf = 0–100 index on fixed log scales (tok/s 5→150: 50%, TTFT 10→0.05 s: 25%, load 180→1 s: 25%) · "
             f"Summary = {W_INTEL}×Intel + {W_PERF}×Perf.\n",
             "| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
    for i, r in enumerate(rows, 1):
        name = r["model"] + ("" if r["load_ok"] is not False else " ⚠ load failed")
        if r["graded"] and r["graded"] < n_q:
            name += f" ({r['graded']}/{n_q} graded)"
        vals = [str(i), name, fmt(r["size_gb"]), fmt(r["load_s"]), fmt(r["ttft_s"], 2), fmt(r["ttfa_s"]),
                fmt(r["tps"]), fmt(r["avg_tokens"]), fmt(r["truncated_pct"]),
                *[fmt(r[a], 0) if r[a] is not None else "–" for a in AREAS],
                f"**{fmt(r['intelligence'])}**", f"**{fmt(r['code_logic'])}**", f"**{fmt(r['perf_index'])}**", f"**{fmt(r['summary'])}**"]
        lines.append("| " + " | ".join(vals) + " |")

    # Efficiency ranking
    erows = sorted([r for r in rows if r.get("efficiency") is not None], key=lambda r: -r["efficiency"])
    eh = ["#", "Model", "GB", "**Intel**", "Median time/answer s", "Mean time/answer s", "Median tokens/answer", "Trunc %",
          "**Useful answers/hour**", "Points per 1k tokens", "**Efficiency**"]
    lines += ["", "## Efficiency ranking — quality per real time and per token",
              "_**Useful answers/hour** = Σ(score/100) ÷ total wall-clock hours over the 70 answers (thinking time and "
              "cut-off answers included — how much correct work you get per hour). **Points per 1k tokens** = total score ÷ "
              "output tokens (verbosity cost). **Efficiency** = "
              f"{W_EFF_Q}×Intel + {W_EFF_T}×time score (median seconds per answer, log 5 s→100 … 300 s→0) + "
              f"{W_EFF_K}×size score (median output tokens, log 150→100 … 6000→0)._\n",
              "| " + " | ".join(eh) + " |", "|" + "---|" * len(eh)]
    for i, r in enumerate(erows, 1):
        lines.append("| " + " | ".join([str(i), r["model"], fmt(r["size_gb"]), f"**{fmt(r['intelligence'])}**",
                     fmt(r["resp_s"]), fmt(r["mean_s"]), fmt(r["med_tokens"], 0), fmt(r["truncated_pct"]),
                     f"**{fmt(r['useful_per_hour'])}**", fmt(r["pts_per_1k_tokens"]), f"**{fmt(r['efficiency'])}**"]) + " |")

    # Practical ranking: coding + logic only (no general knowledge / marketing / finance)
    prows = sorted([r for r in rows if r["practical"] is not None], key=lambda r: -r["practical"])
    phdr = ["#", "Model", "GB", "Prog", "Logic", "Math", "Plan", "**Code+Logic**", "tok/s", "Answer s", "Trunc %", "Perf", "**Practical**"]
    lines += ["", "## Practical ranking — coding & logic",
              f"_Code+Logic = mean of the Programming and Logic scores. Practical = {W_INTEL}×Code+Logic + {W_PERF}×Perf. "
              "Math and Planning are shown for reference but not included; general knowledge, finance and marketing are excluded._\n",
              "| " + " | ".join(phdr) + " |", "|" + "---|" * len(phdr)]
    for i, r in enumerate(prows, 1):
        vals = [str(i), r["model"], fmt(r["size_gb"]), fmt(r["programming"], 0), fmt(r["logic"], 0),
                fmt(r["math"], 0), fmt(r["planning"], 0), f"**{fmt(r['code_logic'])}**", fmt(r["tps"]),
                fmt(r["ttfa_s"]), fmt(r["truncated_pct"]), fmt(r["perf_index"]), f"**{fmt(r['practical'])}**"]
        lines.append("| " + " | ".join(vals) + " |")
    # Hard set (tag "hard"): harder coding / logic + fixed-income risk, larger context
    hq = os.path.join(HERE, "questions_hard.json")
    hraw = {}
    for r in load(os.path.join(RES, "raw_hard.jsonl")):
        hraw[(r["model"], r["qid"])] = r
    hgr = {(g["model"], g["qid"]): g["score"] for g in load(os.path.join(HERE, "grades_hard.jsonl"))}
    if os.path.exists(hq) and hgr:
        hqs = json.load(open(hq, encoding="utf-8"))
        HAREAS = ["coding_hard", "logic_hard", "fixed_income"]
        hrows = []
        full = {m for m in {m for m, _ in hgr} if sum(1 for (mm, _) in hgr if mm == m) >= len(hqs)}
        for m in sorted(full):
            hr = {"model": m}
            for a in HAREAS:
                sc = [hgr[(m, q["id"])] for q in hqs if q["area"] == a and (m, q["id"]) in hgr]
                hr[a] = round(st.mean(sc), 1) if sc else None
            rs = [r for (mm, _), r in hraw.items() if mm == m and not r.get("error")]
            hr["tps"] = med(r.get("server_decode_tps") for r in rs)
            hr["resp_s"] = med(r.get("total_s") for r in rs)
            hr["trunc"] = round(100 * sum(r.get("finish_reason") == "length" for r in rs) / len(rs)) if rs else None
            cl = [hr["coding_hard"], hr["logic_hard"]]
            hr["hard_code_logic"] = round(st.mean(cl), 1) if None not in cl else None
            base = next((r for r in rows if r["model"] == m), {})
            hr["code_logic"] = base.get("code_logic")
            hr["graded"] = sum(1 for (mm, _) in hgr if mm == m)
            comp = [q["id"] for q in hqs if (m, q["id"]) in hraw and hraw[(m, q["id"])].get("finish_reason") == "stop"]
            hr["completed"] = len(comp)
            hr["score_when_completed"] = round(st.mean(hgr[(m, q)] for q in comp if (m, q) in hgr), 1) if comp else None
            for a in HAREAS:
                sc = [hgr[(m, q["id"])] for q in hqs if q["area"] == a and q["id"] in comp and (m, q["id"]) in hgr]
                hr[a + "_completed"] = round(st.mean(sc), 1) if sc else None
            hrows.append(hr)
        hrows.sort(key=lambda r: -(r["hard_code_logic"] or 0))
        hh = ["#", "Model", "Coding (hard)", "Logic (hard)", "**Hard Code+Logic**", "**Fixed income**",
              "Code+Logic (base)", "tok/s", "Median answer time s", "Completed", "Score when completed", "Fixed income when completed"]
        lines += ["", "## Hard set — practical coding, logic & fixed-income risk",
                  f"_{len(hqs)} harder questions (8 coding, 5 logic, 8 fixed-income risk) run on the top models with "
                  "ctx 32768 and max 16384 output tokens. Scores 1–100 graded by Claude._\n",
                  "| " + " | ".join(hh) + " |", "|" + "---|" * len(hh)]
        for i, r in enumerate(hrows, 1):
            nm = r["model"] + (f" ({r['graded']}/{len(hqs)} graded)" if r["graded"] < len(hqs) else "")
            lines.append("| " + " | ".join([str(i), nm, fmt(r["coding_hard"], 0), fmt(r["logic_hard"], 0),
                         f"**{fmt(r['hard_code_logic'])}**", f"**{fmt(r['fixed_income'])}**", fmt(r["code_logic"]),
                         fmt(r["tps"]), fmt(r["resp_s"], 0), f"{r['completed']}/{len(hqs)}",
                         fmt(r["score_when_completed"]), fmt(r["fixed_income_completed"])]) + " |")
        with open(os.path.join(RES, "summary_hard.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(hrows[0].keys()))
            w.writeheader(); w.writerows(hrows)

        # Re-run of over-budget hard answers with recommended sampling and a 32k output budget
        rgr = {(g["model"], g["qid"]): g["score"] for g in load(os.path.join(HERE, "grades_rerun32.jsonl"))}
        rraw = {(r["model"], r["qid"]): r for r in load(os.path.join(RES, "raw_rerun32.jsonl"))}
        if rgr:
            rr = []
            for r in hrows:
                m = r["model"]
                pairs = [q for (mm, q) in rgr if mm == m]
                if not pairs:
                    continue
                new = {q["id"]: rgr.get((m, q["id"]), hgr.get((m, q["id"]))) for q in hqs}
                x = {"model": m, "rerun": len(pairs),
                     "fixed": sum(rraw[(m, q)].get("finish_reason") == "stop" for q in pairs if (m, q) in rraw),
                     "old_cl": r["hard_code_logic"], "old_fi": r["fixed_income"]}
                for a in HAREAS:
                    x[a] = round(st.mean(new[q["id"]] for q in hqs if q["area"] == a), 1)
                x["new_cl"] = round(st.mean([x["coding_hard"], x["logic_hard"]]), 1)
                x["new_fi"] = x["fixed_income"]
                rr.append(x)
            rr.sort(key=lambda x: -x["new_cl"])
            trc = {}
            pth = os.path.join(RES, "truncation_rerun32.json")
            if os.path.exists(pth):
                for v in json.load(open(pth, encoding="utf-8")).values():
                    trc[v["label"]] = trc.get(v["label"], 0) + 1
            lines += ["", "## Re-run: recommended sampling + 32k budget (hard set)",
                      f"_Every hard answer that hit the 16k cap or timed out ({len(rgr)} answers) was re-run with ctx 49152, "
                      "max 32768 output tokens and each model family's recommended sampling (`sampling_presets.json`) instead "
                      "of greedy decoding. Scores below replace the original over-budget answers with the re-run grades; all "
                      f"other answers are unchanged. Still cut off after the re-run: {sum(trc.values())} "
                      f"({', '.join(f'{k} {v}' for k, v in sorted(trc.items(), key=lambda kv: -kv[1]))})._\n",
                      "| Model | Re-run | Now finished | Code+Logic 16k/greedy | **Code+Logic 32k/rec.** | Fixed income 16k/greedy | **Fixed income 32k/rec.** |",
                      "|---|---|---|---|---|---|---|"]
            for x in rr:
                d1 = x["new_cl"] - (x["old_cl"] or 0); d2 = x["new_fi"] - (x["old_fi"] or 0)
                lines.append(f"| {x['model']} | {x['rerun']} | {x['fixed']}/{x['rerun']} | {fmt(x['old_cl'])} | "
                             f"**{fmt(x['new_cl'])}** ({d1:+.1f}) | {fmt(x['old_fi'])} | **{fmt(x['new_fi'])}** ({d2:+.1f}) |")
            with open(os.path.join(RES, "summary_rerun32.csv"), "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(rr[0].keys()))
                w.writeheader(); w.writerows(rr)

    # Main-set cut-offs re-run at 32k with recommended sampling (Qwen3.8, Inkling 2 Mini, Bonsai 2.5)
    mgr = {(g["model"], g["qid"]): g["score"] for g in load(os.path.join(HERE, "grades_rerun32main.jsonl"))}
    if mgr:
        lines += ["", "## Re-run: main-set cut-offs at 32k",
                  "_The main-set answers that hit the 8k cap (Qwen3.8 27B and Flash-Next, Inkling 2 Mini, Ternary-Bonsai-2.5) were re-run with max 32768 tokens and recommended sampling. "
                  "Intelligence = mean of area scores with those answers replaced by the re-run grades. Qwen3.6-27B shown for comparison._\n",
                  "| Model | Re-run | Intelligence 8k | **Intelligence 32k** | Code+Logic 8k | **Code+Logic 32k** |", "|---|---|---|---|---|---|"]
        for m in sorted({m for m, _ in mgr}) + [r["model"] for r in rows if r["model"].startswith("Qwen3.6-27B")]:
            base = next((r for r in rows if r["model"] == m), None)
            if not base:
                continue
            sc = {q["id"]: mgr.get((m, q["id"]), grades.get((m, q["id"]))) for q in qs}
            ar = {a: st.mean(sc[q["id"]] for q in qs if q["area"] == a) for a in AREAS}
            n = sum(1 for (mm, _) in mgr if mm == m)
            lines.append(f"| {m} | {n or '–'} | {fmt(base['intelligence'])} | **{fmt(round(st.mean(ar.values()), 1))}** | "
                         f"{fmt(base['code_logic'])} | **{fmt(round(st.mean(ar[a] for a in PRACTICAL_AREAS), 1))}** |")

    # Over-budget answers: loop vs cycling vs genuine budget limit
    try:
        import subprocess, sys as _sys
        for t in ["", "hard"]:
            subprocess.run([_sys.executable, os.path.join(HERE, "truncation.py")] + (["--tag", t] if t else []),
                           capture_output=True, text=True)
        tm = {}
        for t in ["", "hard"]:
            pth = os.path.join(RES, f"truncation{'_' + t if t else ''}.json")
            if os.path.exists(pth):
                for v in json.load(open(pth, encoding="utf-8")).values():
                    d = tm.setdefault(v["model"], {})
                    d[(t, v["label"])] = d.get((t, v["label"]), 0) + 1
        if tm:
            order = sorted(tm, key=lambda m: -sum(tm[m].values()))
            lines += ["", "## Over-budget answers — looping vs cycling vs genuine budget limit",
                      "_Every answer that hit the output cap (8k main / 16k hard) classified from its last tokens: **loop** = verbatim "
                      "repetition (degenerate), **cycling** = keeps re-checking / restarting or announcing the answer without "
                      "progress, **budget** = still making new progress when cut off (more tokens would likely help). "
                      "Per-answer metrics in `results/truncation*.json`._\n",
                      "| Model | Main: loop | Main: cycling | Main: budget | Hard: loop | Hard: cycling | Hard: budget |",
                      "|---|---|---|---|---|---|---|"]
            for m in order:
                d = tm[m]
                lines.append("| " + " | ".join([m] + [str(d.get((t, l), 0) or "–") for t in ["", "hard"]
                                                       for l in ["loop", "cycling", "budget"]]) + " |")
    except Exception as ex:
        print("truncation section skipped:", ex)

    # Uncensored vs base
    try:
        import uncensored
        ul = uncensored.summary_lines()
        if len(ul) > 2:
            lines += ["", "## Uncensored / abliterated vs base model",
                      "_Δ = uncensored minus base, in score points (area means). \"Changed answers\" = questions whose score "
                      "differs by ≥30 points; per-question details with grading notes in [results/uncensored.md](results/uncensored.md)._\n",
                      *ul]
            uncensored.detail()
    except Exception as ex:
        print("uncensored section skipped:", ex)

    notes_path = os.path.join(HERE, "report_notes.md")
    if os.path.exists(notes_path):
        lines += ["", open(notes_path, encoding="utf-8").read()]
    open(os.path.join(HERE, "REPORT.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"wrote REPORT.md and results/summary.csv ({len(rows)} models)")


if __name__ == "__main__":
    main()
