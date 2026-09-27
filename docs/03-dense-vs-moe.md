# 03 · Dense vs MoE — why same-size models differ ~6x in speed

A worked example from the library: two Gemma 4 models that look alike but decode
very differently.

| Model | Architecture | Total | Active | Disk | Decode |
|-------|--------------|-------|--------|------|--------|
| `gemma-4-31b-it-QAT`     | dense | 30.7B | 30.7B | 17.6 GB | ~9 t/s |
| `gemma-4-26b-A4B-it-QAT` | MoE   | 25.2B | 3.8B  | 14.6 GB | ~50 t/s |

Same vendor, similar names ("31b" vs "26b"), similar file size — but ~5.5x apart
in generation speed. Why?

## The `A4B` is the whole story

`gemma-4-26b-**A4B**` is a **Mixture-of-Experts** model: 26B parameters total, but
a router activates only ~**4B** of them per token. The 31B is **dense** — every
parameter participates in every token.

## Speed follows *active* params, not total

When a model generates a token, the slow step on this hardware is reading the
weights out of memory (memory-bandwidth-bound at batch size 1). Speed is set by
how many weights must be read per token:

- **dense 31B:** reads all ~30.7B weights every token.
- **MoE 26B-A4B:** reads only ~3.8B weights; the other ~21B sit in memory,
  unused for that token.

That's ~8x fewer weights read per token → roughly 5–6x faster decode. The 5 GB
difference in *total* size is not what causes the gap; the active-param ratio is.

## Why the disk size and RAM barely differ

You still have to **store** all 25B params for the MoE — you just don't **read**
all of them each token. Hence near-identical file size and load footprint, wildly
different speed. Two numbers, two jobs:

- **total params** → VRAM/RAM to load + roughly how much it knows
- **active params** → decode speed

## The tradeoff (it's not free)

It shows up in the ratings: the dense 31B scores **39**, the sparse 26B-A4B scores
**31**. Firing all 30B params on every token makes the dense model meaningfully
smarter — but ~5x slower. MoE buys you the **speed of a 4B model with much of the
knowledge of a 25B one**, at the cost of holding the whole thing in memory and
slightly lower quality per active parameter.

This is exactly why the fastest-but-still-smart models in the library are all
`A_B` sparse models: `Qwen3.6-35B-A3B`, `GLM-4.7-Flash`, `gpt-oss-120b/20b`,
`Qwen3-Coder-30B-A3B`.

> Caveat: this is **generation** speed. Prompt/context processing (prefill) is
> compute-bound and the dense-vs-MoE gap there is smaller — but output speed is
> what you feel during use.
