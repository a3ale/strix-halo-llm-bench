# Local LLM Toolkit

A rated catalog of a local `llama.cpp` GGUF model library, plus the analysis and
reasoning behind which models to keep, drop, and run. Built for self-hosted
inference on a **Ryzen AI MAX+ 395 / Radeon 8060S** (Strix Halo, ~128 GB unified
memory) at Q4 quantization.

## What's here

```
strix-halo-llm-bench/
├── README.md                     <- you are here
├── data/
│   ├── models.json               <- source of truth (52 models, structured)
│   └── models.csv                <- same data, flat (spreadsheet / pandas)
├── tools/
│   ├── local-model-catalog.html  <- interactive sortable/filterable catalog + compare
│   ├── gen_data.py               <- regenerates data/models.* from the master list
│   └── efficiency_rank.py        <- re-ranks by smarts+speed+size composite
├── benchmarks/                   <- measured speed + graded quality of every model (see benchmarks/README.md)
└── docs/
    ├── 01-market-landscape.md    <- where open & paid models stand (mid-2026)
    ├── 02-rating-methodology.md  <- how the scores, speed, and size figures are derived
    ├── 03-dense-vs-moe.md        <- why two same-size models differ ~6x in speed
    └── 04-library-cleanup.md     <- what got deleted, why, and the lean kit
```

**Live pages:** [benchmark results](https://a3ale.github.io/strix-halo-llm-bench/benchmarks/site/) · [model catalog](https://a3ale.github.io/strix-halo-llm-bench/tools/local-model-catalog.html)

## Measured benchmark (2026-10, updated 2026-11)

`benchmarks/` holds a measured benchmark of every chat model on the local Lemonade server: 56 models,
91 questions, 4,852 graded answers, with load time, TTFT and tok/s. Start with
[benchmarks/README.md](benchmarks/README.md) and [benchmarks/REPORT.md](benchmarks/REPORT.md);
`benchmarks/site/index.html` is a self-contained results page.

## Key findings (TL;DR)

- **One metric for "smarts":** the Artificial Analysis Intelligence Index (0–65;
  higher is smarter). Numbers in `data/` are from that index where the model is
  benchmarked, otherwise an estimate (`intelligence_estimated: true`).
- **Speed is set by *active* params, not total.** Decode on this hardware is
  memory-bandwidth-bound, so an MoE that activates 3B of its 36B weights decodes
  ~6x faster than a dense 31B — even though both files are ~17 GB. See `docs/03`.
- **Two numbers, two jobs:** *total* params (and GB on disk) = how much RAM/VRAM
  to load it and roughly how much it knows; *active* params = how fast it
  generates.
- **The library was trimmed 53 → 36 models, freeing ~333 GB** with little
  capability loss — mostly superseded generations, duplicate quant variants, and
  oversized models whose ability was already covered by smaller ones. See `docs/04`.
- **Best local picks** (smart *and* fast on this box): `Qwen3.6-27B` (best dense
  quality, ~16 GB), `Qwen3.6-35B-A3B` (efficiency sweet spot, 3B active),
  `Qwen3-Coder-30B-A3B` (coding), with `gemma-4-31b-QAT` + `Qwen3-VL-8B` for
  multimodal.

## Using it

- **Catalog:** open `tools/local-model-catalog.html` in any browser (or VSCode's
  Live Preview). Filter by capability, sort by smarts / speed / size, tick boxes
  to compare models side by side. Removed models are shown struck-through so you
  can see the before/after.
- **Data:** `data/models.json` is the canonical dataset. Edit the master list in
  `tools/gen_data.py` and re-run it to regenerate JSON + CSV.
- **Efficiency ranking:** `python3 tools/efficiency_rank.py` (try `--all`, `--n 50`,
  `--sort speed`). Reweight the three axes at the top of the file.

## Caveats

- Intelligence numbers are a **~mid-2026 snapshot** of a public leaderboard; they
  move. Estimated values (marked) are directional, not measured.
- `decode_tps_strixhalo_q4` is an **estimate** for the Strix Halo box at Q4_K_M.
  It tracks active params but real numbers shift with quant level, context
  length, and prompt-processing vs generation. Drop in one real `llama-bench`
  number and the whole column can be recalibrated.
