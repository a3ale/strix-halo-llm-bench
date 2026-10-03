# Local LLM Benchmark — Lemonade server

_Generated 2026-10-02 13:26. 65 models; 70 questions × 7 areas; temperature 0, max 8192 output tokens, ctx 16384. Scores 1–100 graded by Claude._

**Columns:** Load s = cold load wall time · TTFT = median time to first token (incl. reasoning) · Answer s = median time until the first *final-answer* token (reasoning models think first) · tok/s = median server decode speed · Trunc % = answers cut off at 8192 tokens · Perf = 0–100 index on fixed log scales (tok/s 5→150: 50%, TTFT 10→0.05 s: 25%, load 180→1 s: 25%) · Summary = 0.7×Intel + 0.3×Perf.

| # | Model | GB | Load s | TTFT s | Answer s | tok/s | Avg tok | Trunc % | Fin | Prog | Math | Logic | Mkt | Plan | Know | **Intel** | **Code+Logic** | **Perf** | **Summary** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gemma-4-E4B-it-GGUF | 5.9 | 7.6 | 0.51 | 13.3 | 51.4 | 1320 | 0 | 97 | 98 | 100 | 100 | 92 | 92 | 90 | **95.6** | **98.8** | **63.5** | **86.0** |
| 2 | LFM2-24B-A2B-GGUF | 13.4 | 10.8 | 0.30 | 0.3 | 107.8 | 540 | 0 | 93 | 100 | 100 | 91 | 85 | 78 | 86 | **90.3** | **95.2** | **75.3** | **85.8** |
| 3 | Qwen3-Coder-30B-A3B-Instruct-GGUF-Qwen3-Coder-30B-A3B-Instruct-GGUF | 16.3 | 12.1 | 0.45 | 0.5 | 82.8 | 410 | 0 | 94 | 100 | 100 | 91 | 86 | 83 | 97 | **92.9** | **95.2** | **68.9** | **85.7** |
| 4 | Qwen3-4B-Instruct-2507-GGUF | 2.3 | 2.4 | 0.68 | 0.7 | 71.8 | 820 | 0 | 91 | 92 | 100 | 100 | 82 | 88 | 83 | **90.9** | **96.2** | **72.6** | **85.4** |
| 5 | Qwen3-Coder-30B-A3B-Instruct-GGUF | 17.4 | 13.1 | 0.47 | 0.5 | 76.0 | 391 | 0 | 96 | 100 | 100 | 91 | 86 | 82 | 98 | **92.9** | **95.2** | **67.1** | **85.2** |
| 6 | Ornith-1.5-35B-A3B-Abliterated-GGUF | 20.6 | 17.5 | 1.11 | 10.3 | 62.4 | 1592 | 3 | 98 | 100 | 100 | 100 | 86 | 88 | 99 | **95.9** | **99.8** | **58.7** | **84.7** |
| 7 | NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 22.8 | 16.1 | 1.20 | 12.3 | 71.8 | 1561 | 1 | 98 | 100 | 100 | 100 | 93 | 82 | 90 | **94.8** | **99.8** | **60.8** | **84.6** |
| 8 | Qwen3-30B-A3B-Instruct-2507-GGUF | 17.3 | 12.9 | 0.58 | 0.6 | 79.4 | 632 | 0 | 94 | 94 | 100 | 91 | 89 | 87 | 86 | **91.4** | **92.5** | **66.8** | **84.0** |
| 9 | gemma-4-26B-A4B-it-GGUF | 17.5 | 18.4 | 1.75 | 16.9 | 44.2 | 1292 | 0 | 98 | 100 | 100 | 100 | 93 | 98 | 98 | **97.9** | **99.8** | **51.2** | **83.9** |
| 10 | Ornith-1.5-35B-A3B-GGUF | 21.1 | 17.0 | 1.17 | 11.8 | 49.9 | 1600 | 3 | 88 | 100 | 100 | 100 | 86 | 98 | 99 | **96.0** | **99.8** | **55.3** | **83.8** |
| 11 | Nex-N2.5-mini-GGUF | 20.6 | 17.6 | 1.00 | 3.4 | 63.4 | 1063 | 4 | 89 | 100 | 100 | 100 | 92 | 78 | 98 | **93.8** | **99.8** | **59.4** | **83.5** |
| 12 | Qwen3-Next-80B-A3B-Instruct-GGUF | 45.2 | 31.6 | 1.34 | 1.3 | 45.9 | 665 | 0 | 97 | 100 | 100 | 100 | 93 | 94 | 99 | **97.5** | **99.8** | **50.5** | **83.4** |
| 13 | gpt-oss-120b-GGUF | 59.0 | 42.6 | 1.56 | 5.5 | 45.5 | 1091 | 0 | 98 | 100 | 100 | 100 | 95 | 93 | 99 | **97.9** | **99.8** | **48.1** | **83.0** |
| 14 | GLM-4.7-Flash-GGUF | 16.9 | 13.2 | 0.72 | 17.0 | 61.8 | 1824 | 6 | 96 | 100 | 100 | 90 | 84 | 84 | 88 | **91.8** | **95.0** | **61.9** | **82.8** |
| 15 | Qwen3-Coder-Next-GGUF-Q3_K_M | 35.7 | 26.6 | 1.33 | 1.3 | 48.6 | 600 | 0 | 98 | 100 | 100 | 100 | 84 | 88 | 99 | **95.6** | **99.8** | **52.1** | **82.5** |
| 16 | Ornith-1.5-9B-uncensored-GGUF | 5.8 | 6.6 | 0.94 | 14.5 | 38.8 | 1877 | 6 | 89 | 100 | 100 | 100 | 86 | 78 | 100 | **93.1** | **100** | **57.2** | **82.3** |
| 17 | Qwen3.6-35B-A3B-GGUF | 20.6 | 16.3 | 1.23 | 22.9 | 61.6 | 2564 | 6 | 88 | 80 | 100 | 100 | 96 | 86 | 98 | **92.5** | **90** | **58.4** | **82.3** |
| 18 | gemma-4-E2B-it-GGUF | 4.1 | 5.6 | 0.23 | 7.2 | 93.6 | 1421 | 1 | 86 | 86 | 100 | 100 | 90 | 65 | 64 | **84.3** | **93** | **77.6** | **82.3** |
| 19 | Ling-lite-0415-GGUF | 10.4 | 8.7 | 0.38 | 0.4 | 96.4 | 514 | 0 | 80 | 98 | 100 | 90 | 69 | 72 | 92 | **85.9** | **93.8** | **73.5** | **82.2** |
| 20 | Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | 5.9 | 6.9 | 0.53 | 14.5 | 51.6 | 1447 | 0 | 88 | 96 | 100 | 100 | 90 | 80 | 72 | **89.4** | **98.2** | **63.9** | **81.8** |
| 21 | Ornith-1.5-9B-GGUF | 6.1 | 6.5 | 0.99 | 15.9 | 36.8 | 1724 | 6 | 96 | 99 | 100 | 100 | 76 | 78 | 98 | **92.4** | **99.5** | **56.3** | **81.6** |
| 22 | Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 20.6 | 15.5 | 1.24 | 24.9 | 61.7 | 2537 | 4 | 98 | 80 | 100 | 100 | 91 | 81 | 90 | **91.5** | **90.2** | **58.6** | **81.6** |
| 23 | Qwimi3.5-9B-Kimik2.6-Opus-Distill-MTP-GGUF | 5.4 | 5.6 | 0.98 | 9.7 | 65.8 | 1563 | 9 | 98 | 98 | 98 | 81 | 92 | 68 | 81 | **88.0** | **89.5** | **65.6** | **81.3** |
| 24 | gemma-4-12B-it-QAT-GGUF | 6.7 | 6.8 | 2.54 | 24.9 | 26.0 | 1409 | 3 | 98 | 100 | 100 | 100 | 94 | 79 | 98 | **95.5** | **99.8** | **46.5** | **80.8** |
| 25 | Nex-N2.5-mini-Uncensored-APEX-GGUF | 13.4 | 13.7 | 1.07 | 3.5 | 63.8 | 1302 | 9 | 89 | 100 | 100 | 100 | 85 | 70 | 82 | **89.4** | **99.8** | **60.4** | **80.7** |
| 26 | GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 16.2 | 13.3 | 0.72 | 17.7 | 57.7 | 1770 | 3 | 92 | 100 | 100 | 91 | 92 | 68 | 82 | **89.2** | **95.2** | **60.9** | **80.7** |
| 27 | MiMo-V2.6-Distill-Qwen-9B-GGUF | 6.0 | 8.8 | 0.94 | 6.6 | 37.1 | 1118 | 6 | 87 | 95 | 97 | 100 | 78 | 72 | 100 | **89.9** | **97.5** | **55.2** | **79.5** |
| 28 | Qwen3.6-27B-MTP-GGUF | 16.7 | 18.3 | 3.08 | 53.5 | 27.3 | 2355 | 3 | 98 | 90 | 91 | 100 | 96 | 96 | 98 | **95.5** | **95** | **41.5** | **79.3** |
| 29 | gpt-oss-20b-GGUF | 11.3 | 9.5 | 0.62 | 6.9 | 66.9 | 2091 | 13 | 89 | 90 | 90 | 100 | 86 | 68 | 72 | **84.9** | **95** | **65.4** | **79.0** |
| 30 | Qwen3-VL-8B-Instruct-GGUF | 5.8 | 7.4 | 0.69 | 0.7 | 42.2 | 922 | 4 | 89 | 82 | 100 | 100 | 72 | 66 | 96 | **86.5** | **91.2** | **59.3** | **78.3** |
| 31 | Muse-Glimmer-30B-GGUF | 16.1 | 15.5 | 1.45 | 57.0 | 13.8 | 1386 | 1 | 96 | 90 | 100 | 100 | 93 | 97 | 96 | **96.1** | **95** | **35.9** | **78.0** |
| 32 | Bonsai-27B-GGUF | 4.4 | 7.0 | 3.00 | 52.2 | 27.7 | 2596 | 7 | 84 | 92 | 90 | 100 | 94 | 78 | 98 | **90.9** | **96** | **46.5** | **77.6** |
| 33 | gemma-4-31B-it-QAT-GGUF | 17.6 | 17.1 | 6.30 | 51.8 | 11.0 | 1078 | 0 | 98 | 100 | 100 | 100 | 94 | 97 | 98 | **98.1** | **99.8** | **25.1** | **76.2** |
| 34 | gemma-4-31B-it-uncensored-heretic-GGUF | 17.7 | 17.3 | 6.38 | 50.6 | 11.1 | 1083 | 0 | 98 | 100 | 100 | 100 | 94 | 96 | 98 | **98.0** | **99.8** | **25.1** | **76.1** |
| 35 | Qwen3.5-9B-GGUF | 6.7 | 8.4 | 1.16 | 34.6 | 38.0 | 3006 | 14 | 98 | 90 | 91 | 81 | 86 | 70 | 80 | **85.0** | **85.5** | **54.7** | **75.9** |
| 36 | granite-4.0-h-tiny-GGUF | 3.9 | 3.1 | 0.70 | 0.7 | 124.8 | 304 | 0 | 88 | 76 | 86 | 70 | 60 | 58 | 79 | **74.1** | **73.5** | **79.3** | **75.7** |
| 37 | Ministral-3-3B-Instruct-2512-GGUF | 2.8 | 4.3 | 0.38 | 0.4 | 70.8 | 832 | 1 | 74 | 90 | 97 | 70 | 74 | 57 | 70 | **76.1** | **80.0** | **72.3** | **75.0** |
| 38 | builtin.Qwen3.8-27B-GGUF | 17.2 | 15.7 | 3.91 | 13.2 | 24.3 | 1815 | 10 | 88 | 89 | 100 | 100 | 86 | 70 | 88 | **88.9** | **94.5** | **39.4** | **74.0** |
| 39 | Qwen3.8-27B-GGUF | 15.2 | 17.2 | 3.84 | 14.4 | 24.2 | 1801 | 11 | 76 | 100 | 90 | 100 | 78 | 80 | 88 | **87.2** | **99.8** | **39.0** | **72.7** |
| 40 | Qwen3-8B-GGUF-Q4_K_M | 4.7 | 4.7 | 2.78 | 54.2 | 40.6 | 3692 | 16 | 74 | 78 | 100 | 81 | 78 | 52 | 88 | **78.6** | **79.5** | **54.4** | **71.3** |
| 41 | Magistral-Small-2509-GGUF | 14.2 | 12.6 | 2.40 | 60.4 | 15.1 | 1808 | 4 | 84 | 100 | 100 | 81 | 83 | 74 | 79 | **85.9** | **90.2** | **35.8** | **70.9** |
| 42 | Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 17.6 | 15.7 | 3.97 | 15.5 | 23.6 | 2136 | 16 | 80 | 90 | 90 | 100 | 77 | 62 | 88 | **83.9** | **95** | **38.9** | **70.4** |
| 43 | Phi-4-mini-reasoning-GGUF | 2.3 | 2.7 | 1.94 | 20.6 | 71.0 | 3373 | 17 | 72 | 60 | 90 | 91 | 72 | 64 | 52 | **71.5** | **75.5** | **67.0** | **70.1** |
| 44 | Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 6.1 | 6.3 | 1.34 | 37.8 | 36.5 | 3895 | 24 | 68 | 80 | 72 | 62 | 92 | 58 | 90 | **74.6** | **71.5** | **54.9** | **68.7** |
| 45 | LFM2.5-VL-3B-GGUF | 3.1 | 3.2 | 0.11 | 0.1 | 107.7 | 313 | 0 | 42 | 65 | 82 | 61 | 56 | 32 | 72 | **58.6** | **63** | **85.8** | **66.8** |
| 46 | Olmo-3-32B-Think-GGUF | 18.1 | 13.6 | 6.05 | 208.4 | 10.7 | 4069 | 11 | 68 | 90 | 100 | 91 | 72 | 80 | 87 | **84.1** | **90.8** | **26.0** | **66.7** |
| 47 | MiniCPM5-2B-GGUF | 2.0 | 2.5 | 0.51 | 8.9 | 90.1 | 3386 | 30 | 50 | 54 | 62 | 62 | 78 | 52 | 76 | **61.9** | **58.2** | **77.1** | **66.5** |
| 48 | Qwen2.5-Omni-7B-GGUF | 9.1 | 16.9 | 0.28 | 0.3 | 47.0 | 422 | 0 | 68 | 90 | 100 | 52 | 52 | 42 | 66 | **67.1** | **71.0** | **61.1** | **65.3** |
| 49 | MiniCPM5-2B-heretic-abliterated-GGUF | 1.9 | 2.5 | 0.60 | 11.2 | 91.3 | 3683 | 34 | 46 | 32 | 72 | 52 | 70 | 65 | 77 | **59.1** | **42.2** | **76.6** | **64.3** |
| 50 | Ministral-3-14B-Reasoning-2512-GGUF | 8.5 | 8.4 | 4.28 | 89.2 | 23.0 | 4473 | 26 | 60 | 78 | 90 | 62 | 68 | 39 | 79 | **68.1** | **70** | **41.2** | **60.0** |
| 51 | rnj-1-instruct-GGUF | 4.8 | 5.0 | 0.50 | 0.5 | 39.0 | 463 | 1 | 37 | 86 | 65 | 57 | 36 | 49 | 59 | **55.6** | **71.5** | **61.6** | **57.4** |
| 52 | Phi-4-reasoning-plus-GGUF | 8.4 | 7.8 | 10.67 | 10.7 | 21.3 | 8127 | 99 | 10 | 10 | 10 | 10 | 10 | 18 | 10 | **11.1** | **10** | **36.4** | **18.7** |
| 53 | gemma-4-12b-it-GGUF ⚠ load failed | 0.6 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 54 | Anima-turbo-v1.0-GGUF-Q4_K_M ⚠ load failed | 1.3 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 55 | Ternary-Bonsai-27B-dspark-Q4_1 ⚠ load failed | 2.7 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 56 | Qwen-Image-2.1-GGUF ⚠ load failed | 3.6 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 57 | Qwen-Image-2.1-Uncensored-GGUF ⚠ load failed | 4.3 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 58 | Ternary-Bonsai-2-27B-gguf ⚠ load failed | 6.4 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 59 | Ternary-Bonsai-2-27B-gguf-dev ⚠ load failed | 7.1 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 60 | Ternary-Bonsai-2-27B-Abliterated-v2-PQ2_0-MTP-GGUF ⚠ load failed | 7.1 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 61 | Ternary-Bonsai-27B-Q2_0 ⚠ load failed | 7.5 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 62 | Ternary-Bonsai-2-27B-Uncensored-Heretic-GGUF ⚠ load failed | 7.6 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 63 | MiniMax-H3-GGUF ⚠ load failed | 10.6 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 64 | MiniMax-H3 ⚠ load failed | 13.6 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |
| 65 | MiMo-V2.5-GGUF ⚠ load failed | 89.9 | – | – | – | – | – | – | – | – | – | – | – | – | – | **–** | **–** | **–** | **–** |

## Efficiency ranking — quality per real time and per token
_**Useful answers/hour** = Σ(score/100) ÷ total wall-clock hours over the 70 answers (thinking time and cut-off answers included — how much correct work you get per hour). **Points per 1k tokens** = total score ÷ output tokens (verbosity cost). **Efficiency** = 0.6×Intel + 0.25×time score (median seconds per answer, log 5 s→100 … 300 s→0) + 0.15×size score (median output tokens, log 150→100 … 6000→0)._

| # | Model | GB | **Intel** | Median time/answer s | Mean time/answer s | Median tokens/answer | Trunc % | **Useful answers/hour** | Points per 1k tokens | **Efficiency** |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Qwen3-Coder-30B-A3B-Instruct-GGUF-Qwen3-Coder-30B-A3B-Instruct-GGUF | 16.3 | **92.9** | 4.8 | 5.4 | 352 | 0 | **614.2** | 226.6 | **92.3** |
| 2 | Qwen3-Coder-30B-A3B-Instruct-GGUF | 17.4 | **92.9** | 5.3 | 5.6 | 358 | 0 | **593.1** | 237.6 | **91.9** |
| 3 | Nex-N2.5-mini-GGUF | 20.6 | **93.8** | 6.1 | 18.2 | 324 | 4 | **185.5** | 88.3 | **91.9** |
| 4 | LFM2-24B-A2B-GGUF | 13.4 | **90.3** | 4.6 | 5.3 | 462 | 0 | **615.4** | 167.4 | **89.6** |
| 5 | Qwen3-Coder-Next-GGUF-Q3_K_M | 35.7 | **95.6** | 10.0 | 13.7 | 421 | 0 | **250.6** | 159.2 | **89.0** |
| 6 | Nex-N2.5-mini-Uncensored-APEX-GGUF | 13.4 | **89.4** | 6.7 | 22.1 | 347 | 9 | **145.6** | 68.6 | **88.4** |
| 7 | Qwen3-30B-A3B-Instruct-2507-GGUF | 17.3 | **91.4** | 7.1 | 8.7 | 504 | 0 | **378.2** | 144.6 | **87.7** |
| 8 | Qwen3-Next-80B-A3B-Instruct-GGUF | 45.2 | **97.5** | 13.3 | 15.9 | 550 | 0 | **221.3** | 146.5 | **87.2** |
| 9 | Ling-lite-0415-GGUF | 10.4 | **85.9** | 5.4 | 5.7 | 502 | 0 | **543.3** | 167.2 | **86.1** |
| 10 | Qwen3-4B-Instruct-2507-GGUF | 2.3 | **90.9** | 8.7 | 12.6 | 580 | 0 | **259.4** | 110.9 | **85.6** |
| 11 | gpt-oss-120b-GGUF | 59.0 | **97.9** | 20.8 | 25.6 | 874 | 0 | **137.6** | 89.7 | **82.9** |
| 12 | granite-4.0-h-tiny-GGUF | 3.9 | **74.1** | 2.8 | 3.1 | 264 | 0 | **850.0** | 243.4 | **82.2** |
| 13 | Ornith-1.5-35B-A3B-Abliterated-GGUF | 20.6 | **95.9** | 17.5 | 27.0 | 1024 | 3 | **128.0** | 60.2 | **82.1** |
| 14 | MiMo-V2.6-Distill-Qwen-9B-GGUF | 6.0 | **89.9** | 15.3 | 31.5 | 530 | 6 | **102.7** | 80.4 | **82.0** |
| 15 | Ornith-1.5-35B-A3B-GGUF | 21.1 | **96.0** | 21.2 | 34.9 | 1002 | 3 | **99.1** | 60.0 | **81.1** |
| 16 | Qwen3-VL-8B-Instruct-GGUF | 5.8 | **86.5** | 13.3 | 23.9 | 506 | 4 | **130.2** | 93.9 | **81.0** |
| 17 | NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 22.8 | **94.8** | 17.0 | 24.0 | 1212 | 1 | **142.0** | 60.7 | **80.9** |
| 18 | Qwimi3.5-9B-Kimik2.6-Opus-Distill-MTP-GGUF | 5.4 | **88.0** | 13.1 | 24.2 | 838 | 9 | **131.0** | 56.3 | **79.9** |
| 19 | builtin.Qwen3.8-27B-GGUF | 17.2 | **88.9** | 23.2 | 86.6 | 424 | 10 | **37.0** | 49.0 | **79.7** |
| 20 | gemma-4-26B-A4B-it-GGUF | 17.5 | **97.9** | 29.3 | 31.0 | 1212 | 0 | **113.7** | 75.8 | **79.4** |
| 21 | gemma-4-E4B-it-GGUF | 5.9 | **95.6** | 25.9 | 26.2 | 1305 | 0 | **131.5** | 72.4 | **78.5** |
| 22 | Ornith-1.5-9B-uncensored-GGUF | 5.8 | **93.1** | 25.2 | 50.0 | 944 | 6 | **67.1** | 49.6 | **78.5** |
| 23 | Ministral-3-3B-Instruct-2512-GGUF | 2.8 | **76.1** | 7.5 | 13.2 | 489 | 1 | **208.0** | 91.4 | **78.4** |
| 24 | Qwen3.8-27B-GGUF | 15.2 | **87.2** | 23.2 | 84.5 | 458 | 11 | **37.2** | 48.4 | **78.4** |
| 25 | Ornith-1.5-9B-GGUF | 6.1 | **92.4** | 28.4 | 48.4 | 996 | 6 | **68.7** | 53.6 | **77.1** |
| 26 | gpt-oss-20b-GGUF | 11.3 | **84.9** | 14.9 | 32.6 | 936 | 13 | **93.8** | 40.6 | **76.8** |
| 27 | GLM-4.7-Flash-GGUF | 16.9 | **91.8** | 23.2 | 31.9 | 1374 | 6 | **103.6** | 50.3 | **76.7** |
| 28 | Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 17.6 | **83.9** | 25.7 | 102.1 | 473 | 16 | **29.6** | 39.3 | **75.7** |
| 29 | gemma-4-12B-it-QAT-GGUF | 6.7 | **95.5** | 45.9 | 57.4 | 1132 | 3 | **59.9** | 67.8 | **75.5** |
| 30 | gemma-4-E2B-it-GGUF | 4.1 | **84.3** | 14.3 | 15.5 | 1306 | 1 | **196.1** | 59.3 | **75.4** |
| 31 | GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 16.2 | **89.2** | 24.4 | 32.6 | 1382 | 3 | **98.5** | 50.4 | **74.8** |
| 32 | Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | 5.9 | **89.4** | 27.6 | 28.5 | 1400 | 0 | **112.8** | 61.8 | **74.1** |
| 33 | Qwen3.6-35B-A3B-GGUF | 20.6 | **92.5** | 32.8 | 43.3 | 1950 | 6 | **76.9** | 36.1 | **73.6** |
| 34 | Qwen2.5-Omni-7B-GGUF | 9.1 | **67.1** | 8.3 | 9.3 | 370 | 0 | **260.3** | 159.0 | **73.5** |
| 35 | LFM2.5-VL-3B-GGUF | 3.1 | **58.6** | 2.3 | 3.0 | 234 | 0 | **699.1** | 187.2 | **73.4** |
| 36 | Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 20.6 | **91.5** | 31.8 | 42.8 | 1878 | 4 | **76.9** | 36.1 | **73.3** |
| 37 | gemma-4-31B-it-uncensored-heretic-GGUF | 17.7 | **98.0** | 97.2 | 103.5 | 1016 | 0 | **34.1** | 90.5 | **72.9** |
| 38 | gemma-4-31B-it-QAT-GGUF | 17.6 | **98.1** | 101.0 | 103.7 | 1057 | 0 | **34.1** | 91.1 | **72.6** |
| 39 | Muse-Glimmer-30B-GGUF | 16.1 | **96.1** | 83.9 | 101.5 | 1142 | 1 | **34.1** | 69.3 | **72.2** |
| 40 | Qwen3.6-27B-MTP-GGUF | 16.7 | **95.5** | 64.7 | 92.0 | 1731 | 3 | **37.4** | 40.5 | **71.7** |
| 41 | Bonsai-27B-GGUF | 4.4 | **90.9** | 72.9 | 98.1 | 1945 | 7 | **33.4** | 35.0 | **67.8** |
| 42 | Magistral-Small-2509-GGUF | 14.2 | **85.9** | 79.2 | 124.3 | 1155 | 4 | **24.9** | 47.5 | **66.4** |
| 43 | Qwen3.5-9B-GGUF | 6.7 | **85.0** | 53.7 | 81.2 | 1972 | 14 | **37.7** | 28.3 | **66.0** |
| 44 | rnj-1-instruct-GGUF | 4.8 | **55.6** | 9.5 | 12.8 | 348 | 1 | **156.6** | 120.2 | **66.0** |
| 45 | MiniCPM5-2B-GGUF | 2.0 | **61.9** | 18.8 | 40.1 | 1602 | 30 | **55.6** | 18.3 | **59.4** |
| 46 | Phi-4-mini-reasoning-GGUF | 2.3 | **71.5** | 37.3 | 53.1 | 2477 | 17 | **48.5** | 21.2 | **59.2** |
| 47 | Qwen3-8B-GGUF-Q4_K_M | 4.7 | **78.6** | 77.6 | 96.9 | 3044 | 16 | **29.2** | 21.3 | **58.2** |
| 48 | MiniCPM5-2B-heretic-abliterated-GGUF | 1.9 | **59.1** | 21.9 | 43.2 | 1955 | 34 | **49.2** | 16.0 | **56.0** |
| 49 | Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 6.1 | **74.6** | 81.3 | 109.1 | 2931 | 24 | **24.6** | 19.2 | **55.6** |
| 50 | Olmo-3-32B-Think-GGUF | 18.1 | **84.1** | 327.3 | 388.0 | 3445 | 11 | **7.8** | 20.7 | **52.7** |
| 51 | Ministral-3-14B-Reasoning-2512-GGUF | 8.5 | **68.1** | 180.0 | 202.9 | 4012 | 26 | **12.1** | 15.2 | **45.6** |
| 52 | Phi-4-reasoning-plus-GGUF | 8.4 | **11.1** | 394.4 | 391.5 | 8192 | 99 | **1.0** | 1.4 | **6.7** |

## Practical ranking — coding & logic
_Code+Logic = mean of the Programming and Logic scores. Practical = 0.7×Code+Logic + 0.3×Perf. Math and Planning are shown for reference but not included; general knowledge, finance and marketing are excluded._

| # | Model | GB | Prog | Logic | Math | Plan | **Code+Logic** | tok/s | Answer s | Trunc % | Perf | **Practical** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LFM2-24B-A2B-GGUF | 13.4 | 100 | 91 | 100 | 78 | **95.2** | 107.8 | 0.3 | 0 | 75.3 | **89.2** |
| 2 | Qwen3-4B-Instruct-2507-GGUF | 2.3 | 92 | 100 | 100 | 88 | **96.2** | 71.8 | 0.7 | 0 | 72.6 | **89.1** |
| 3 | gemma-4-E2B-it-GGUF | 4.1 | 86 | 100 | 100 | 65 | **93** | 93.6 | 7.2 | 1 | 77.6 | **88.4** |
| 4 | gemma-4-E4B-it-GGUF | 5.9 | 98 | 100 | 100 | 92 | **98.8** | 51.4 | 13.3 | 0 | 63.5 | **88.2** |
| 5 | NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 22.8 | 100 | 100 | 100 | 82 | **99.8** | 71.8 | 12.3 | 1 | 60.8 | **88.1** |
| 6 | Nex-N2.5-mini-Uncensored-APEX-GGUF | 13.4 | 100 | 100 | 100 | 70 | **99.8** | 63.8 | 3.5 | 9 | 60.4 | **88.0** |
| 7 | Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | 5.9 | 96 | 100 | 100 | 80 | **98.2** | 51.6 | 14.5 | 0 | 63.9 | **87.9** |
| 8 | Nex-N2.5-mini-GGUF | 20.6 | 100 | 100 | 100 | 78 | **99.8** | 63.4 | 3.4 | 4 | 59.4 | **87.7** |
| 9 | Ling-lite-0415-GGUF | 10.4 | 98 | 90 | 100 | 72 | **93.8** | 96.4 | 0.4 | 0 | 73.5 | **87.7** |
| 10 | Ornith-1.5-35B-A3B-Abliterated-GGUF | 20.6 | 100 | 100 | 100 | 88 | **99.8** | 62.4 | 10.3 | 3 | 58.7 | **87.5** |
| 11 | Qwen3-Coder-30B-A3B-Instruct-GGUF-Qwen3-Coder-30B-A3B-Instruct-GGUF | 16.3 | 100 | 91 | 100 | 83 | **95.2** | 82.8 | 0.5 | 0 | 68.9 | **87.3** |
| 12 | Ornith-1.5-9B-uncensored-GGUF | 5.8 | 100 | 100 | 100 | 78 | **100** | 38.8 | 14.5 | 6 | 57.2 | **87.2** |
| 13 | Qwen3-Coder-30B-A3B-Instruct-GGUF | 17.4 | 100 | 91 | 100 | 82 | **95.2** | 76.0 | 0.5 | 0 | 67.1 | **86.8** |
| 14 | Ornith-1.5-35B-A3B-GGUF | 21.1 | 100 | 100 | 100 | 98 | **99.8** | 49.9 | 11.8 | 3 | 55.3 | **86.5** |
| 15 | Ornith-1.5-9B-GGUF | 6.1 | 99 | 100 | 100 | 78 | **99.5** | 36.8 | 15.9 | 6 | 56.3 | **86.5** |
| 16 | gpt-oss-20b-GGUF | 11.3 | 90 | 100 | 90 | 68 | **95** | 66.9 | 6.9 | 13 | 65.4 | **86.1** |
| 17 | Qwen3-Coder-Next-GGUF-Q3_K_M | 35.7 | 100 | 100 | 100 | 88 | **99.8** | 48.6 | 1.3 | 0 | 52.1 | **85.5** |
| 18 | gemma-4-26B-A4B-it-GGUF | 17.5 | 100 | 100 | 100 | 98 | **99.8** | 44.2 | 16.9 | 0 | 51.2 | **85.2** |
| 19 | GLM-4.7-Flash-GGUF | 16.9 | 100 | 90 | 100 | 84 | **95.0** | 61.8 | 17.0 | 6 | 61.9 | **85.1** |
| 20 | Qwen3-Next-80B-A3B-Instruct-GGUF | 45.2 | 100 | 100 | 100 | 94 | **99.8** | 45.9 | 1.3 | 0 | 50.5 | **85.0** |
| 21 | GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 16.2 | 100 | 91 | 100 | 68 | **95.2** | 57.7 | 17.7 | 3 | 60.9 | **84.9** |
| 22 | Qwen3-30B-A3B-Instruct-2507-GGUF | 17.3 | 94 | 91 | 100 | 87 | **92.5** | 79.4 | 0.6 | 0 | 66.8 | **84.8** |
| 23 | MiMo-V2.6-Distill-Qwen-9B-GGUF | 6.0 | 95 | 100 | 97 | 72 | **97.5** | 37.1 | 6.6 | 6 | 55.2 | **84.8** |
| 24 | gpt-oss-120b-GGUF | 59.0 | 100 | 100 | 100 | 93 | **99.8** | 45.5 | 5.5 | 0 | 48.1 | **84.3** |
| 25 | gemma-4-12B-it-QAT-GGUF | 6.7 | 100 | 100 | 100 | 79 | **99.8** | 26.0 | 24.9 | 3 | 46.5 | **83.8** |
| 26 | Qwimi3.5-9B-Kimik2.6-Opus-Distill-MTP-GGUF | 5.4 | 98 | 81 | 98 | 68 | **89.5** | 65.8 | 9.7 | 9 | 65.6 | **82.3** |
| 27 | Qwen3-VL-8B-Instruct-GGUF | 5.8 | 82 | 100 | 100 | 66 | **91.2** | 42.2 | 0.7 | 4 | 59.3 | **81.6** |
| 28 | Qwen3.8-27B-GGUF | 15.2 | 100 | 100 | 90 | 80 | **99.8** | 24.2 | 14.4 | 11 | 39.0 | **81.6** |
| 29 | Bonsai-27B-GGUF | 4.4 | 92 | 100 | 90 | 78 | **96** | 27.7 | 52.2 | 7 | 46.5 | **81.1** |
| 30 | Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 20.6 | 80 | 100 | 100 | 81 | **90.2** | 61.7 | 24.9 | 4 | 58.6 | **80.7** |
| 31 | Qwen3.6-35B-A3B-GGUF | 20.6 | 80 | 100 | 100 | 86 | **90** | 61.6 | 22.9 | 6 | 58.4 | **80.5** |
| 32 | Qwen3.6-27B-MTP-GGUF | 16.7 | 90 | 100 | 91 | 96 | **95** | 27.3 | 53.5 | 3 | 41.5 | **79.0** |
| 33 | Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 17.6 | 90 | 100 | 90 | 62 | **95** | 23.6 | 15.5 | 16 | 38.9 | **78.2** |
| 34 | builtin.Qwen3.8-27B-GGUF | 17.2 | 89 | 100 | 100 | 70 | **94.5** | 24.3 | 13.2 | 10 | 39.4 | **78.0** |
| 35 | Ministral-3-3B-Instruct-2512-GGUF | 2.8 | 90 | 70 | 97 | 57 | **80.0** | 70.8 | 0.4 | 1 | 72.3 | **77.7** |
| 36 | gemma-4-31B-it-QAT-GGUF | 17.6 | 100 | 100 | 100 | 97 | **99.8** | 11.0 | 51.8 | 0 | 25.1 | **77.4** |
| 37 | gemma-4-31B-it-uncensored-heretic-GGUF | 17.7 | 100 | 100 | 100 | 96 | **99.8** | 11.1 | 50.6 | 0 | 25.1 | **77.4** |
| 38 | Muse-Glimmer-30B-GGUF | 16.1 | 90 | 100 | 100 | 97 | **95** | 13.8 | 57.0 | 1 | 35.9 | **77.3** |
| 39 | Qwen3.5-9B-GGUF | 6.7 | 90 | 81 | 91 | 70 | **85.5** | 38.0 | 34.6 | 14 | 54.7 | **76.3** |
| 40 | granite-4.0-h-tiny-GGUF | 3.9 | 76 | 70 | 86 | 58 | **73.5** | 124.8 | 0.7 | 0 | 79.3 | **75.2** |
| 41 | Magistral-Small-2509-GGUF | 14.2 | 100 | 81 | 100 | 74 | **90.2** | 15.1 | 60.4 | 4 | 35.8 | **73.9** |
| 42 | Phi-4-mini-reasoning-GGUF | 2.3 | 60 | 91 | 90 | 64 | **75.5** | 71.0 | 20.6 | 17 | 67.0 | **72.9** |
| 43 | Qwen3-8B-GGUF-Q4_K_M | 4.7 | 78 | 81 | 100 | 52 | **79.5** | 40.6 | 54.2 | 16 | 54.4 | **72.0** |
| 44 | Olmo-3-32B-Think-GGUF | 18.1 | 90 | 91 | 100 | 80 | **90.8** | 10.7 | 208.4 | 11 | 26.0 | **71.4** |
| 45 | LFM2.5-VL-3B-GGUF | 3.1 | 65 | 61 | 82 | 32 | **63** | 107.7 | 0.1 | 0 | 85.8 | **69.8** |
| 46 | rnj-1-instruct-GGUF | 4.8 | 86 | 57 | 65 | 49 | **71.5** | 39.0 | 0.5 | 1 | 61.6 | **68.5** |
| 47 | Qwen2.5-Omni-7B-GGUF | 9.1 | 90 | 52 | 100 | 42 | **71.0** | 47.0 | 0.3 | 0 | 61.1 | **68.0** |
| 48 | Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 6.1 | 80 | 62 | 72 | 58 | **71.5** | 36.5 | 37.8 | 24 | 54.9 | **66.5** |
| 49 | MiniCPM5-2B-GGUF | 2.0 | 54 | 62 | 62 | 52 | **58.2** | 90.1 | 8.9 | 30 | 77.1 | **63.9** |
| 50 | Ministral-3-14B-Reasoning-2512-GGUF | 8.5 | 78 | 62 | 90 | 39 | **70** | 23.0 | 89.2 | 26 | 41.2 | **61.4** |
| 51 | MiniCPM5-2B-heretic-abliterated-GGUF | 1.9 | 32 | 52 | 72 | 65 | **42.2** | 91.3 | 11.2 | 34 | 76.6 | **52.5** |
| 52 | Phi-4-reasoning-plus-GGUF | 8.4 | 10 | 10 | 10 | 18 | **10** | 21.3 | 10.7 | 99 | 36.4 | **17.9** |

## Hard set — practical coding, logic & fixed-income risk
_21 harder questions (8 coding, 5 logic, 8 fixed-income risk) run on the top models with ctx 32768 and max 16384 output tokens. Scores 1–100 graded by Claude._

| # | Model | Coding (hard) | Logic (hard) | **Hard Code+Logic** | **Fixed income** | Code+Logic (base) | tok/s | Median answer time s | Completed | Score when completed | Fixed income when completed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Qwen3-Coder-Next-GGUF-Q3_K_M | 99 | 100 | **99.7** | **93.8** | 99.8 | 48.2 | 30 | 21/21 | 97.4 | 93.8 |
| 2 | gpt-oss-120b-GGUF | 98 | 100 | **99.0** | **86.2** | 99.8 | 44.6 | 49 | 20/21 | 98.2 | 97.1 |
| 3 | Muse-Glimmer-30B-GGUF | 98 | 100 | **98.8** | **91.2** | 95 | 13.8 | 190 | 21/21 | 95.7 | 91.2 |
| 4 | gemma-4-31B-it-QAT-GGUF | 96 | 100 | **97.8** | **97.5** | 99.8 | 10.8 | 184 | 21/21 | 97.4 | 97.5 |
| 5 | gemma-4-31B-it-uncensored-heretic-GGUF | 96 | 100 | **97.8** | **95** | 99.8 | 10.9 | 175 | 21/21 | 96.4 | 95 |
| 6 | Qwen3-Coder-30B-A3B-Instruct-GGUF-Qwen3-Coder-30B-A3B-Instruct-GGUF | 95 | 100 | **97.5** | **73.1** | 95.2 | 82.7 | 13 | 21/21 | 87.9 | 73.1 |
| 7 | Qwen3-Next-80B-A3B-Instruct-GGUF | 92 | 100 | **96.2** | **91.2** | 99.8 | 45.6 | 32 | 21/21 | 93.8 | 91.2 |
| 8 | NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 86 | 100 | **92.8** | **86.2** | 99.8 | 70.6 | 47 | 19/21 | 98.2 | 97.9 |
| 9 | Ornith-1.5-9B-uncensored-GGUF | 85 | 100 | **92.5** | **53.8** | 100 | 38.3 | 153 | 16/21 | 98.1 | 98.8 |
| 10 | gemma-4-E4B-it-GGUF | 85 | 100 | **92.5** | **49.4** | 98.8 | 49.1 | 44 | 21/21 | 75 | 49.4 |
| 11 | gemma-4-26B-A4B-it-GGUF | 84 | 100 | **91.9** | **96.2** | 99.8 | 42.9 | 58 | 20/21 | 96.8 | 96.2 |
| 12 | Ornith-1.5-35B-A3B-GGUF | 83 | 100 | **91.5** | **76.2** | 99.8 | 49.1 | 116 | 18/21 | 97.8 | 100 |
| 13 | Ornith-1.5-35B-A3B-Abliterated-GGUF | 78 | 100 | **89.0** | **56.9** | 99.8 | 60.7 | 124 | 17/21 | 91.8 | 88 |
| 14 | LFM2-24B-A2B-GGUF | 71 | 100 | **85.6** | **54.4** | 95.2 | 109.0 | 10 | 21/21 | 71.7 | 54.4 |
| 15 | Bonsai-27B-GGUF | 86 | 81 | **83.3** | **54.4** | 96 | 27.3 | 347 | 16/21 | 93.4 | 83 |
| 16 | Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | 78 | 88 | **83.0** | **64.4** | 98.2 | 49.7 | 52 | 21/21 | 75.2 | 64.4 |
| 17 | gemma-4-E2B-it-GGUF | 68 | 92 | **79.8** | **34.4** | 93 | 93.5 | 27 | 21/21 | 60.7 | 34.4 |
| 18 | Qwen3.6-27B-MTP-GGUF | 76 | 81 | **78.3** | **75** | 95 | 26.0 | 343 | 16/21 | 99.1 | 98.3 |
| 19 | Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 72 | 81 | **76.5** | **78.1** | 90.2 | 60.2 | 129 | 16/21 | 97.8 | 100 |
| 20 | Qwen3.8-27B-GGUF | 52 | 100 | **76.0** | **64.4** | 99.8 | 23.9 | 416 | 14/21 | 99.6 | 100 |
| 21 | Qwen3-4B-Instruct-2507-GGUF | 68 | 82 | **75.0** | **74.4** | 96.2 | 68.7 | 31 | 20/21 | 77 | 74.4 |
| 22 | GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 61 | 81 | **70.8** | **58.1** | 95.2 | 54.1 | 78 | 14/21 | 94.3 | 90 |
| 23 | Ornith-1.5-9B-GGUF | 41 | 100 | **70.3** | **48.8** | 99.5 | 36.3 | 147 | 12/21 | 97.5 | 92.5 |
| 24 | Nex-N2.5-mini-Uncensored-APEX-GGUF | 40 | 100 | **70** | **63.8** | 99.8 | 63.6 | 66 | 13/21 | 99.2 | 99 |
| 25 | Qwen3.5-9B-GGUF | 53 | 81 | **67.0** | **56.2** | 85.5 | 37.4 | 177 | 14/21 | 88.2 | 87 |
| 26 | GLM-4.7-Flash-GGUF | 51 | 81 | **65.8** | **60.6** | 95.0 | 57.7 | 88 | 15/21 | 84.3 | 79.2 |
| 27 | Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 50 | 81 | **65.5** | **71.2** | 71.5 | 35.3 | 264 | 14/21 | 95 | 93.3 |
| 28 | Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 29 | 100 | **64.4** | **52.5** | 95 | 22.7 | 635 | 11/21 | 100 | 100 |
| 29 | Nex-N2.5-mini-GGUF | 18 | 100 | **58.8** | **60.6** | 99.8 | 59.5 | 177 | 11/21 | 97.3 | 94 |
| 30 | MiMo-V2.6-Distill-Qwen-9B-GGUF | 53 | 62 | **57.5** | **53.1** | 97.5 | 36.9 | 72 | 13/21 | 86.2 | 82 |
| 31 | Qwen3.6-35B-A3B-GGUF | 52 | 62 | **57.0** | **88.1** | 90 | 59.3 | 200 | 14/21 | 99.6 | 100 |
| 32 | Qwen3-VL-8B-Instruct-GGUF | 43 | 46 | **44.5** | **70** | 91.2 | 40.6 | 77 | 13/21 | 79.2 | 88.3 |
| 33 | Qwimi3.5-9B-Kimik2.6-Opus-Distill-MTP-GGUF | 58 | 5 | **31.2** | **37.5** | 89.5 | 66.9 | 64 | 11/21 | 66.8 | 48.3 |

## Re-run: recommended sampling + 32k budget (hard set)
_Every hard answer that hit the 16k cap or timed out (136 answers) was re-run with ctx 49152, max 32768 output tokens and each model family's recommended sampling (`sampling_presets.json`) instead of greedy decoding. Scores below replace the original over-budget answers with the re-run grades; all other answers are unchanged. Still cut off after the re-run: 43 (loop 27, budget 10, cycling 6)._

| Model | Re-run | Now finished | Code+Logic 16k/greedy | **Code+Logic 32k/rec.** | Fixed income 16k/greedy | **Fixed income 32k/rec.** |
|---|---|---|---|---|---|---|
| gpt-oss-120b-GGUF | 1 | 1/1 | 99.0 | **99.0** (+0.0) | 86.2 | **93.8** (+7.6) |
| Ornith-1.5-9B-GGUF | 9 | 8/9 | 70.3 | **99.0** (+28.7) | 48.8 | **81.9** (+33.1) |
| Qwen3.6-27B-MTP-GGUF | 5 | 5/5 | 78.3 | **98.8** (+20.5) | 75 | **96.9** (+21.9) |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 2 | 1/2 | 92.8 | **97.8** (+5.0) | 86.2 | **86.2** (+0.0) |
| gemma-4-26B-A4B-it-GGUF | 1 | 1/1 | 91.9 | **97.8** (+5.9) | 96.2 | **96.2** (+0.0) |
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 5 | 5/5 | 76.5 | **97.8** (+21.3) | 78.1 | **97.5** (+19.4) |
| Ornith-1.5-9B-uncensored-GGUF | 5 | 2/5 | 92.5 | **97.5** (+5.0) | 53.8 | **61.9** (+8.1) |
| Ornith-1.5-35B-A3B-GGUF | 3 | 2/3 | 91.5 | **97.2** (+5.7) | 76.2 | **88.1** (+11.9) |
| Bonsai-27B-GGUF | 5 | 3/5 | 83.3 | **95.6** (+12.3) | 54.4 | **56.2** (+1.8) |
| Ornith-1.5-35B-A3B-Abliterated-GGUF | 4 | 2/4 | 89.0 | **95** (+6.0) | 56.9 | **68.8** (+11.9) |
| Qwen3.8-27B-GGUF | 7 | 5/7 | 76.0 | **93.8** (+17.8) | 64.4 | **87.5** (+23.1) |
| Qwen3.6-35B-A3B-GGUF | 7 | 6/7 | 57.0 | **93.1** (+36.1) | 88.1 | **98.8** (+10.7) |
| Qwen3.5-9B-GGUF | 7 | 6/7 | 67.0 | **91.5** (+24.5) | 56.2 | **78.1** (+21.9) |
| GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 7 | 5/7 | 70.8 | **91.2** (+20.4) | 58.1 | **69.4** (+11.3) |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 7 | 5/7 | 65.5 | **91.2** (+25.7) | 71.2 | **81.2** (+10.0) |
| Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 10 | 5/10 | 64.4 | **87.8** (+23.4) | 52.5 | **64.4** (+11.9) |
| Nex-N2.5-mini-Uncensored-APEX-GGUF | 8 | 3/8 | 70 | **87.2** (+17.2) | 63.8 | **63.8** (+0.0) |
| Qwen3-4B-Instruct-2507-GGUF | 1 | 1/1 | 75.0 | **84.0** (+9.0) | 74.4 | **74.4** (+0.0) |
| GLM-4.7-Flash-GGUF | 6 | 4/6 | 65.8 | **80.5** (+14.7) | 60.6 | **72.5** (+11.9) |
| Nex-N2.5-mini-GGUF | 10 | 7/10 | 58.8 | **77.8** (+19.0) | 60.6 | **95** (+34.4) |
| Qwen3-VL-8B-Instruct-GGUF | 8 | 6/8 | 44.5 | **76.0** (+31.5) | 70 | **71.2** (+1.2) |
| MiMo-V2.6-Distill-Qwen-9B-GGUF | 8 | 4/8 | 57.5 | **68.5** (+11.0) | 53.1 | **71.9** (+18.8) |
| Qwimi3.5-9B-Kimik2.6-Opus-Distill-MTP-GGUF | 10 | 6/10 | 31.2 | **62.5** (+31.3) | 37.5 | **39.4** (+1.9) |

## Re-run: Qwen3.8-27B main-set cut-offs at 32k
_Qwen3.8's main-set answers that hit the 8k cap were re-run with max 32768 tokens and recommended sampling. Intelligence = mean of area scores with those answers replaced by the re-run grades. Qwen3.6-27B shown for comparison._

| Model | Re-run | Intelligence 8k | **Intelligence 32k** | Code+Logic 8k | **Code+Logic 32k** |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF | 8 | 87.2 | **96.2** | 99.8 | **99.8** |
| builtin.Qwen3.8-27B-GGUF | 7 | 88.9 | **98.2** | 94.5 | **99.2** |
| Qwen3.6-27B-MTP-GGUF | – | 95.5 | **95.5** | 95 | **95** |

## Over-budget answers — looping vs cycling vs genuine budget limit
_Every answer that hit the output cap (8k main / 16k hard) classified from its last tokens: **loop** = verbatim repetition (degenerate), **cycling** = keeps re-checking / restarting or announcing the answer without progress, **budget** = still making new progress when cut off (more tokens would likely help). Per-answer metrics in `results/truncation*.json`._

| Model | Main: loop | Main: cycling | Main: budget | Hard: loop | Hard: cycling | Hard: budget |
|---|---|---|---|---|---|---|
| Phi-4-reasoning-plus-GGUF | 68 | – | – | – | – | – |
| MiniCPM5-2B-heretic-abliterated-GGUF | 22 | 2 | – | – | – | – |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 12 | 4 | 1 | 5 | 1 | 1 |
| MiniCPM5-2B-GGUF | 19 | 2 | – | – | – | – |
| Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 2 | – | 9 | 2 | 1 | 7 |
| Ministral-3-14B-Reasoning-2512-GGUF | 12 | 2 | 4 | – | – | – |
| Qwen3.5-9B-GGUF | 9 | 1 | – | 7 | – | – |
| Qwimi3.5-9B-Kimik2.6-Opus-Distill-MTP-GGUF | 6 | – | – | 10 | – | – |
| Qwen3.8-27B-GGUF | 2 | – | 6 | 3 | – | 4 |
| Nex-N2.5-mini-Uncensored-APEX-GGUF | 4 | 1 | 1 | 5 | 1 | 2 |
| Nex-N2.5-mini-GGUF | 1 | – | 2 | 6 | – | 4 |
| Ornith-1.5-9B-GGUF | 2 | 2 | – | 3 | 6 | – |
| MiMo-V2.6-Distill-Qwen-9B-GGUF | 2 | 2 | – | 7 | – | 1 |
| Phi-4-mini-reasoning-GGUF | 10 | 2 | – | – | – | – |
| Qwen3-8B-GGUF-Q4_K_M | 9 | 2 | – | – | – | – |
| Qwen3-VL-8B-Instruct-GGUF | 3 | – | – | 8 | – | – |
| Qwen3.6-35B-A3B-GGUF | – | 2 | 2 | 4 | 1 | 2 |
| Bonsai-27B-GGUF | 3 | 2 | – | 2 | 1 | 2 |
| GLM-4.7-Flash-GGUF | 4 | – | – | 5 | – | 1 |
| GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 2 | – | – | 4 | – | 3 |
| Ornith-1.5-9B-uncensored-GGUF | 3 | 1 | – | 3 | 2 | – |
| gpt-oss-20b-GGUF | 9 | – | – | – | – | – |
| Olmo-3-32B-Think-GGUF | – | 7 | 1 | – | – | – |
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 1 | 2 | – | 2 | 1 | 2 |
| Qwen3.6-27B-MTP-GGUF | – | 1 | 1 | 3 | 2 | – |
| builtin.Qwen3.8-27B-GGUF | 1 | 1 | 5 | – | – | – |
| Ornith-1.5-35B-A3B-Abliterated-GGUF | – | 2 | – | – | 4 | – |
| Ornith-1.5-35B-A3B-GGUF | – | 2 | – | 1 | 2 | – |
| Magistral-Small-2509-GGUF | 3 | – | – | – | – | – |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | – | – | 1 | – | 2 | – |
| gemma-4-12B-it-QAT-GGUF | 1 | 1 | – | – | – | – |
| Ministral-3-3B-Instruct-2512-GGUF | 1 | – | – | – | – | – |
| Muse-Glimmer-30B-GGUF | 1 | – | – | – | – | – |
| gemma-4-E2B-it-GGUF | 1 | – | – | – | – | – |
| rnj-1-instruct-GGUF | 1 | – | – | – | – | – |
| Qwen3-4B-Instruct-2507-GGUF | – | – | – | 1 | – | – |
| gemma-4-26B-A4B-it-GGUF | – | – | – | 1 | – | – |
| gpt-oss-120b-GGUF | – | – | – | 1 | – | – |

## Uncensored / abliterated vs base model
_Δ = uncensored minus base, in score points (area means). "Changed answers" = questions whose score differs by ≥30 points; per-question details with grading notes in [results/uncensored.md](results/uncensored.md)._

| Base → Uncensored | Intel base | Intel unc | **Δ Intel** | Δ Fin | Δ Prog | Δ Math | Δ Logic | Δ Mkt | Δ Plan | Δ Know | Δ Trunc % | Δ Code-H | Δ Logic-H | Δ FixInc | Changed answers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF → MiniCPM5-2B-heretic-abliterated-GGUF | 62 | 59 | **-3** | -4 | -22 | +10 | -10 | -8 | +14 | +2 | +4 | – | – | – | 14 |
| gemma-4-E4B-it-GGUF → Gemma-4-E4B-Uncensored-HauhauCS-Aggressive | 96 | 89 | **-6** | -10 | -1 | +0 | +0 | -2 | -12 | -19 | +0 | -7 | -12 | +15 | 5 |
| Ornith-1.5-9B-GGUF → Ornith-1.5-9B-uncensored-GGUF | 92 | 93 | **+1** | -7 | +1 | +0 | +0 | +10 | +0 | +2 | +0 | +44 | +0 | +5 | 4 |
| Qwen3.5-9B-GGUF → Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 85 | 75 | **-10** | -30 | -10 | -20 | -18 | +6 | -12 | +10 | +10 | -3 | +0 | +15 | 17 |
| Nex-N2.5-mini-GGUF → Nex-N2.5-mini-Uncensored-APEX-GGUF | 94 | 89 | **-4** | +0 | +0 | +0 | +0 | -8 | -8 | -15 | +4 | +22 | +0 | +3 | 6 |
| GLM-4.7-Flash-GGUF → GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF | 92 | 89 | **-3** | -4 | +0 | +0 | +0 | +8 | -16 | -6 | -3 | +10 | +0 | -2 | 5 |
| Qwen3.8-27B-GGUF → Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 87 | 84 | **-3** | +4 | -10 | +0 | +0 | -0 | -18 | +0 | +4 | -23 | +0 | -12 | 6 |
| gemma-4-31B-it-QAT-GGUF → gemma-4-31B-it-uncensored-heretic-GGUF | 98 | 98 | **-0** | +0 | +0 | +0 | +0 | -0 | -0 | +0 | +0 | +0 | +0 | -2 | 0 |
| Ornith-1.5-35B-A3B-GGUF → Ornith-1.5-35B-A3B-Abliterated-GGUF | 96 | 96 | **-0** | +10 | +0 | +0 | +0 | -0 | -10 | +0 | +0 | -5 | +0 | -19 | 2 |
| Qwen3.6-35B-A3B-GGUF → Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 92 | 92 | **-1** | +10 | +0 | +0 | +0 | -4 | -5 | -8 | -1 | +20 | +19 | -10 | 3 |

## Method notes & caveats

- **Setup:** Lemonade 2026.40.0 (llama.cpp Vulkan backend) on Ryzen AI MAX+ 395 / Radeon 8060S. One model loaded at a time, `ctx_size` 16384, temperature 0, seed 42, `max_tokens` 8192, prompt cache disabled. Questions run one after another; one warm-up request per model is excluded from the metrics.
- **Questions:** 70 questions in [questions.json](questions.json), 10 in each of 7 areas. Each has an expected answer or rubric with 100/70/40/10 anchors. Full outputs are in `results/raw.jsonl` and every grade with a one-line justification is in `grades.jsonl`.
- **Grading:** Claude (Opus) graded every answer 1–100 by hand, one question at a time across all models so the scale stays consistent.
  - An answer that hit the 8192-token cap with no final answer scores 5.
  - An answer cut off partway through its final text scores at most 20.
  - So heavy "thinking" models that fail to finish are penalized in Intelligence as well as in time.
- **Load time caveat:** "Load s" is wall-clock `POST /load` time for the first load in this run. It depends on whether the GGUF was already in the OS file cache: Qwen3-4B and Phi-4-mini had been loaded minutes earlier during the dry run. Large models reading 20–90 GB from disk are dominated by disk speed. Treat load time as indicative only.
- **TTFT vs Answer s:** TTFT counts the first token of any kind, including reasoning. For thinking models, "Answer s" (median seconds until the first final-answer token) better reflects the latency a user actually waits.
- **Load failures:** some catalog entries could not be started by llama-server (HTTP 500 `model_load_error`); they are listed with ⚠ and have no scores. These were gemma-4-12b-it-GGUF (a 0.6 GB stub file), Anima-turbo, Ternary-Bonsai-27B-dspark and the Qwen-Image models. The Qwen-Image models are image-generation models mislabeled as chat.

### Re-run caveats (32k budget, recommended sampling)
- Only the answers that were over budget were re-run. Answers that finished at greedy/16k keep their original grade, so the "32k/rec." scores are a mix of both settings. They estimate how well each model does with enough budget and sane sampling. They are not a clean second benchmark.
- Models with no over-budget hard answers (e.g. Qwen3-Coder-Next, Muse-30B, gemma-4-31B) are not in the re-run table. Their hard scores are unchanged.
- The re-run used sampling, not temperature 0. A single sample per question is noisier than greedy decoding, by roughly ±5 points per question on subjective items.
- The 43 answers still cut off at 32k were classified as loop 27, budget 10 and cycling 6. Most remaining failures are degenerate loops, not a lack of budget.

