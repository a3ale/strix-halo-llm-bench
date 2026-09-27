# 02 · Rating Methodology

How every column in the catalog and `data/models.json` is derived, and what each
one actually tells you.

## Intelligence (`intelligence_aa_index`)

The **Artificial Analysis Intelligence Index** — a single 0–65 score that blends
~10 evaluations spanning reasoning, agentic tool use, coding, long-context,
knowledge, and instruction following (GDPval, τ²-Bench, Terminal-Bench Hard,
SciCode, AA-LCR, AA-Omniscience, Humanity's Last Exam, GPQA Diamond, IFBench,
CritPt). Higher = smarter.

- Where a model (or its base) is on the index, that number is used directly.
- Where it isn't (older models, specialized coders/vision/OCR, community
  distills), the value is an **estimate** from the base model and published
  benchmarks, flagged `intelligence_estimated: true` (dashed box in the catalog).
- Reasoning and non-reasoning variants of the same model are collapsed to the
  best score, since that reflects the model at its strongest.
- `null` = a task-specific model not meaningfully on the index (e.g. an OCR
  model).

## Decode speed (`decode_tps_strixhalo_q4`)

Estimated **generation** speed in tokens/sec on a **Ryzen AI MAX+ 395 / Radeon
8060S** at Q4_K_M.

The reasoning: at batch size 1, token generation is **memory-bandwidth-bound** —
the bottleneck is reading model weights out of memory, not arithmetic. So:

```
decode tok/s  ≈  memory_bandwidth  /  (bytes read per token)
bytes read per token  ≈  ACTIVE_params × bytes_per_weight   (≈0.6 B/weight at Q4)
```

The Strix Halo's unified LPDDR5X gives ~256 GB/s theoretical (≈half effective in
practice for llama.cpp). Estimates were calibrated against known real-world
numbers (e.g. Qwen3-30B-A3B ≈ 55–70 t/s, dense 70B ≈ 4–5 t/s) and assigned by
active-param bracket:

| Active params | ~tok/s | | Dense params | ~tok/s |
|---------------|--------|-|--------------|--------|
| 3B (MoE)      | 55–60  | | 1–2B         | 80–95  |
| ~4B           | 45–50  | | 3–4B         | 48–50  |
| 5B            | ~40    | | 7–9B         | 27–30  |
| ~13B          | ~24    | | 12–14B       | 17–18  |
| 15B           | ~20    | | 24B          | ~11    |
| 22B           | ~16    | | 27–36B       | 8–9    |
|               |        | | 70B+         | 4–5    |

The catalog's 3-bar indicator is just a coarse tier of this (≥40 = full, 15–39 =
two, <15 = one).

**Caveats:** ballpark only. Real numbers move with quant level (Q4 vs Q6/Q8),
context length (KV cache grows the read), and prompt-processing vs generation
(prefill is compute-bound and behaves differently). One real `llama-bench` figure
is enough to recalibrate the whole column.

## Size (`size_gb_q4`, `params_total_b`, `params_active_b`)

- `size_gb_q4` is the on-disk footprint of the Q4 GGUF (from the actual library).
- **Total params** = how much RAM/VRAM is needed to *load* the model, and a rough
  proxy for how much it knows.
- **Active params** = how many weights run per token → sets decode speed.
- For dense models, active = total. For MoE, active << total. `architecture` is
  `dense`, `MoE`, or `hybrid` accordingly. (See `docs/03` for why this split
  matters so much.)

## Tool-calling (`tool_calling`)

Qualitative support for function/tool calling, by model family:

- **Native** — first-class tool/agent support (Qwen3.x, GLM-4.x, gpt-oss,
  Mistral/Ministral, Nemotron, `rnj-1`, Llama 3.x, MiMo, Seed-OSS).
- **Good** — works well via standard templates.
- **Limited** — possible via prompt templates, not a strength (e.g. Gemma, Phi).
- **No** — task-specific, not a tool/agent model (e.g. olmOCR).

## Variants and forks

- **QAT** (quantization-aware-trained): same model, holds quality better at ~4-bit
  — preferred when running Q4. Duplicates of a base were dropped in favor of QAT.
- **Uncensored / heretic / abliterated**: community fine-tunes with safety
  guardrails removed; **same base intelligence and speed** as the model they
  derive from.
