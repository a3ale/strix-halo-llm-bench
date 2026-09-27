# 04 · Library Cleanup

The library went from **53 → 36 models, freeing ~333 GB**, with little capability
loss. The cuts fell into clear patterns.

## Redundancy patterns

1. **Superseded generations** — a newer model in the library beats them on every
   axis. The whole Gemma 3 line, the 2024 Mistrals, and Llama-3.3-70B.
2. **Duplicate quant variants** — keep the QAT build (better at 4-bit), drop the
   plain one. Same for keeping one copy of a model held in two forms.
3. **Oversized for their score** — big files whose ability is already covered by a
   smaller, smarter model (the "big-load" tag). Nemotron-Super-120B (80 GB, index
   36) is beaten by Qwen3.6-27B (16 GB, index 46).
4. **Redundant specialists** — three coding models collapsed to the fast Qwen3
   coder; extra Nemotron Nanos overlapping Qwen3.6-35B-A3B.
5. **Uncensored forks** — same ability as their base; **kept by choice** here, not
   dropped.

## The 16 removed

| Model | GB | Reason |
|-------|----|--------|
| NVIDIA-Nemotron-3-Super-120B-A12B | 80.1 | 80 GB for index 36; Qwen3.6-27B is smarter in 16 GB |
| Qwen3-Coder-Next | 45.2 | duplicated Qwen3-Coder-30B-A3B, which is smaller & faster |
| Llama-3.3-70B-Instruct | 39.6 | 2024-era, index 14, slow (~4.5 t/s); dominated everywhere |
| Kimi-Dev-72B | 32.1 | 72B dense coder, slow; coding covered by Qwen3 coders |
| NVIDIA-Nemotron-3-Nano-30B-A3B | 22.8 | overlapped Qwen3.6-35B-A3B |
| Qwen3.5-35B-A3B | 20.6 | superseded by Qwen3.6-35B-A3B (same size, +6 smarter) |
| gemma-4-31b-it | 18.5 | duplicate of the QAT build kept |
| gemma-4-26b-A4B-it | 16.8 | duplicate of the QAT build kept |
| gemma-3-27b-it-qat | 15.3 | prev-gen Gemma, beaten by Gemma 4 |
| Devstral-Small-2-24B | 14.2 | redundant coder |
| gemma-3-12b-it | 7.6 | superseded by Gemma 4 12B |
| Mistral-Nemo-Instruct-2407 | 7.0 | 2024 model, entry-level now |
| Mistral-7B-Instruct-v0.3 | 4.1 | classic 2024 7B, superseded by Ministral 3 |
| gemma-3n-E4B-it-text | 4.0 | superseded by Gemma 4 E4B |
| gemma-3-4b-it | 3.1 | superseded by Gemma 4 E-series / 4B |
| NVIDIA-Nemotron-3-Nano-4B | 2.6 | redundant tiny model |

(All 16 are retained in `data/models.json` with `status: "removed"` and a reason,
so they're easy to reconsider.)

## What was kept, and why

- **Daily drivers:** `Qwen3.6-27B` (best dense quality) and `Qwen3.6-35B-A3B`
  (fast smart MoE).
- **Coding/agents:** `Qwen3-Coder-30B-A3B` + the tiny tool-native `rnj-1`.
- **Multimodal:** `gemma-4-31b-QAT`, `Qwen3-VL-8B`; `nemotron-omni` for audio in;
  `olmOCR-2` for PDF→Markdown.
- **Long context:** `Seed-OSS-36B` (512K).
- **Big-load kept by choice:** `MiMo-V2.5` (smartest, ~90 GB) and `gpt-oss-120b`
  (OpenAI tool/reasoning style).
- **Uncensored forks kept by choice** (Qwen3.6 / Gemma 4 variants).

## A lean kit

If trimming further to a tight, no-overlap set (well under 150 GB):

`Qwen3.6-27B` + `Qwen3.6-35B-A3B` (general) · `Qwen3-Coder-30B-A3B` + `rnj-1`
(code/agents) · `gemma-4-31b-QAT` + `Qwen3-VL-8B` (multimodal) · one 9B for speed
· `Seed-OSS-36B` and `olmOCR-2` only if long-context or OCR are needed · optionally
one "big smart" (`gpt-oss-120b` or `MiMo-V2.5`).
