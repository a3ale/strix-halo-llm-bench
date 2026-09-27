#!/usr/bin/env python3
"""
efficiency_rank.py  -  Re-rank models by "best to actually run", not just smartest.

Reads ../data/models.json and scores each model on a composite of three
equally-weighted, min-max-normalized axes:

    intelligence   (AA index, higher better)
    speed          (estimated decode tok/s on Strix Halo, higher better)
    compactness    (total params, log-scaled, smaller better == easier to load)

This is the same logic used to find the local sweet spots (the small, fast MoEs
rise; the trillion-param / dense-70B giants sink). Tweak WEIGHTS to taste.

Usage:
    python3 efficiency_rank.py                # kept models, top 20
    python3 efficiency_rank.py --all          # include removed models
    python3 efficiency_rank.py --n 50         # show more rows
    python3 efficiency_rank.py --sort speed   # or: intel | size | name
"""
import json, math, os, argparse

WEIGHTS = {"intelligence": 0.34, "speed": 0.33, "compactness": 0.33}

def load():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.normpath(os.path.join(here, "..", "data", "models.json"))) as f:
        return json.load(f)["models"]

def norm(vals):
    lo, hi = min(vals), max(vals)
    span = (hi - lo) or 1.0
    return lambda x: (x - lo) / span

def efficiency(models):
    # OCR / null-intelligence and group rows are skipped for scoring
    pool = [m for m in models
            if m["intelligence_aa_index"] is not None
            and m["decode_tps_strixhalo_q4"] is not None
            and "(group)" not in m["name"]]
    nI = norm([m["intelligence_aa_index"] for m in pool])
    nS = norm([m["decode_tps_strixhalo_q4"] for m in pool])
    nC = norm([math.log10(m["params_total_b"]) for m in pool])  # small total -> high after inversion
    for m in pool:
        i = nI(m["intelligence_aa_index"])
        s = nS(m["decode_tps_strixhalo_q4"])
        c = 1 - nC(math.log10(m["params_total_b"]))
        m["_eff"] = 100 * (WEIGHTS["intelligence"]*i + WEIGHTS["speed"]*s + WEIGHTS["compactness"]*c)
    return pool

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="include removed models")
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--sort", choices=["eff","intel","speed","size","name"], default="eff")
    a = ap.parse_args()

    models = load()
    if not a.all:
        models = [m for m in models if m["status"] == "kept"]
    rows = efficiency(models)

    keyfn = {
        "eff":   (lambda m: -m["_eff"]),
        "intel": (lambda m: -m["intelligence_aa_index"]),
        "speed": (lambda m: -m["decode_tps_strixhalo_q4"]),
        "size":  (lambda m: m["params_total_b"]),
        "name":  (lambda m: m["name"].lower()),
    }[a.sort]
    rows.sort(key=keyfn)

    print(f"{'#':>2}  {'model':34}{'arch':6}{'tot':>7}{'act':>6}{'GB':>7}{'intl':>5}{'t/s':>6}{'eff':>6}")
    print("-" * 84)
    for n, m in enumerate(rows[:a.n], 1):
        tot = f"{m['params_total_b']:.0f}B" if m['params_total_b'] < 1000 else f"{m['params_total_b']/1000:.1f}T"
        arch = "MoE" if m["architecture"].startswith("MoE") else ("hyb" if "hybrid" in m["architecture"] else "dns")
        flag = " *" if m["status"] == "removed" else ""
        print(f"{n:>2}  {m['name'][:32]:34}{arch:6}{tot:>7}{m['params_active_b']:>5.0f}B"
              f"{m['size_gb_q4'] or 0:>6.1f}{m['intelligence_aa_index']:>5}"
              f"{m['decode_tps_strixhalo_q4']:>6.0f}{m['_eff']:>6.0f}{flag}")
    print("\n* = removed from library  |  eff = intelligence+speed+compactness composite (0-100)")

if __name__ == "__main__":
    main()
