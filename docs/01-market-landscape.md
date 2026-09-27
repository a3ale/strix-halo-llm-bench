# 01 · Market Landscape (mid-2026)

Context for the local catalog: where the models you can download sit relative to
the broader market. All numbers are the **Artificial Analysis Intelligence Index**
(blends reasoning, coding, knowledge, and agentic evals; 0–65, higher is smarter),
reasoning/non-reasoning variants collapsed to each model's best score.

## Top open-weights models

The open frontier is dominated by Chinese labs (Moonshot, Xiaomi, DeepSeek,
Z.ai/Zhipu, MiniMax, Alibaba). Leading the pack:

| Model | Maker | Index | Size (total / active) |
|-------|-------|-------|-----------------------|
| MiniMax-M3 | MiniMax | 55 | ~230B / 10B |
| Kimi K2.6 | Moonshot | 54 | ~1T / 32B |
| MiMo-V2.5-Pro | Xiaomi | 54 | ~1T / 42B |
| DeepSeek V4 Pro | DeepSeek | 52 | 1.6T / 49B |
| GLM-5.1 | Z.ai | 51 | 744B / 40B |
| MiniMax-M2.7 | MiniMax | 50 | 230B / 10B |
| MiMo-V2.5 | Xiaomi | 49 | 310B / 15B |
| DeepSeek V4 Flash | DeepSeek | 47 | 284B / 13B |
| Qwen3.6 27B | Alibaba | 46 | 27.8B dense |

Western open-weights presence thins out fast above ~35: Google (Gemma 4), NVIDIA
(Nemotron), Mistral, Cohere, and OpenAI's `gpt-oss` are the main entries.

## Where the paid frontier sits

The very top of the combined board is entirely proprietary, but the lead over
open weights is only single digits:

| Model | Maker | Index | Access |
|-------|-------|-------|--------|
| Claude Fable 5 | Anthropic | 65 | proprietary |
| Claude Opus 4.8 | Anthropic | 61 | proprietary |
| GPT-5.5 | OpenAI | 60 | proprietary |
| Claude Opus 4.7 | Anthropic | 57 | proprietary |
| Gemini 3.1 Pro | Google | 57 | proprietary |
| Qwen3.7 Max | Alibaba | 57 | proprietary (API) |
| Gemini 3.5 Flash | Google | 55 | proprietary |
| **MiniMax-M3** | MiniMax | **55** | **open (weights releasing)** |
| **Kimi K2.6 / MiMo-V2.5-Pro** | Moonshot / Xiaomi | **54** | **open** |

So the best open weights land ~6–11 points behind the frontier. Notable market
structure: Alibaba runs both lanes (proprietary Qwen "Max/Plus" tiers above its
own open Qwen3.x weights), and Meta has effectively flipped — its frontier model
is now proprietary while open Llama has fallen far down the board.

## When speed and size matter (the efficiency view)

Re-ranking by "best to actually run" (intelligence + decode speed + compactness)
rather than raw smarts flips the order: the trillion-parameter giants that top
the smartness list sink, and small fast MoEs rise. The standouts are sparse
models with few active params — `Qwen3.6-35B-A3B`, `GLM-4.7-Flash`, `gpt-oss`,
`Step Flash`, Qwen's `A3B` line. This is the logic behind the local picks; see
`tools/efficiency_rank.py` to reproduce and reweight it.

> Numbers are a mid-2026 snapshot of a public leaderboard and will drift.
