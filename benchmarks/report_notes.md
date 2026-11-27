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

### Round 2 (2026-10-24/25): Qwen3.8-Flash-Next, MTP and Strata
- **Stack:** Lemonade 2026.43.3, llama.cpp Vulkan b11856. The machine has **96 GB** of RAM (not 128), and Windows gives the GPU about 76 GB. The 180B MoE therefore runs as **ISTA-DASLab GSQ-RCO IQ3_S** (79 GB on disk, about 55 GB on the GPU; llama.cpp keeps the 29 GB n-gram/PLE table off the GPU). Its uncensored pair is **SC117 GSQ-RCO-abliterated IQ3_S**, built with the same recipe.
- **Same protocol as the other models:** main 8k greedy, hard 16k greedy, then 32k re-runs of over-budget answers with recommended sampling.
- **Accuracy is excellent, verbosity is extreme.** Every answer that finished was correct or near-perfect: 100 on all hard logic and fixed-income questions, and Dijkstra and the blocking queue passed every code test. But hard answers need 20–32k tokens, which is 15–25 minutes each at ~21 tok/s. At 16k, 9 of 21 hard answers were cut off; at 32k only HCD04 (expression parser) still fails, on both models.
- **Abliteration costs about 9 points on the hard set** (94.8 → 86.0 at 32k), mostly from 3 answers still unfinished at 32k. It also loses factual reliability: on the fictional-book question it looped at greedy, and at 32k it invented a false source.
- **MTP (multi-token prediction) in Lemonade:** upstream llama.cpp `--spec-type draft-mtp` with the 2.2 GB MTP head (`mtp-Qwen3.8-Flash-Next-Q4_0.gguf`). Lemonade adds it automatically when the model is registered with a `draft` checkpoint; `-md` can't be passed in `llamacpp_args`.
  - The sweep in `results/mtp_sweep.jsonl` (3 greedy prompts) gave 21.4 tok/s without MTP and **32.9 tok/s with it (+54%)**.
  - Draft length 2/3/4/6 and p-min 0.75 all land at 31.8–32.9 tok/s, with 77–96% of drafts accepted.
  - In the benchmark, the abliterated model ran with MTP and the base model without it, so their tok/s columns differ for that reason. Greedy answers are not affected.
- **GPU busy only ~20%:** Flash-Next decode is limited by kernel-launch and graph overhead (QSA, hyper-connections, PLE), not by memory bandwidth. It uses roughly 60 GB/s of about 256 GB/s.
- **Strata (dedicated Flash-Next engine) does not run on this Windows setup.** The HIP engine 0.1.48 stops at load with `cannot pin … unspecified launch failure, nor place it in VRAM`: pinning host memory fails, and the BIOS reserves only 0.3 GB of dedicated VRAM. Its documented Windows layout uses a 64 GB carve-out. It is parked because the decision was no BIOS changes. Strata's published Strix Halo figures (about 54–60 tok/s) are on Linux; its 100+ tok/s figures are on NVIDIA.

### Round 3 (2026-11-26/27): Inkling 2 Mini and Ternary-Bonsai-2.5
- **Stack:** Lemonade 2026.48.3, llama.cpp Vulkan **b12804** (the default backend). The ROCm nightly runner is pinned to b1388, because b1389 sees 0 MiB of GPU memory.
  - **Stack check:** gemma-4-26B-A4B decodes at 43.5 tok/s on b12804, against 42.6 on b11856 and 43.7 on b12233. No regression compared with the earlier rounds.
- **Inkling 2 Mini** (Thinking Machines, 2026-11-20): unsloth `UD-Q4_K_M`, 16.1 GB. The vision projector `mmproj-F16` and the `dspark` draft head were downloaded but not used in the benchmark.
  - **Main set:** Intel 90.6 at 25.3 tok/s. Math and Logic are 100.
  - **Truncation:** 5 of 70 answers hit the 8k cap. 4 of them loop (FIN10, PLN03, PLN09, KNW05 cycling); PRG08 runs out of budget.
  - **Graded answers:** every answer that finished scored ≥75.
  - **Compared with similar sizes:** below gemma-4-26B-A4B (97.9 at 44 tok/s) and Qwen3.6-27B (95.5).
- **Ternary-Bonsai-2.5-27B** (PrismML, 2026-11-24): `Q2_0`, 7.7 GB. Stock llama.cpp runs only the `Q2_0` files. `PQ2_0` and `PTQ1_0` need PrismML's fork, which is why every Bonsai 2 file "load failed" in round 1.
  - **Main set:** Intel 86.3 at 22.4 tok/s, with **Code+Logic 100**.
  - **Truncation:** all lost points come from 9 answers over budget at the 8k cap: FIN01/02/10, PLN01/07/10, MKT05/10, KNW05. 5 run out of budget (it does long arithmetic by hand), 3 cycle and 1 loops. Every answer that finished scored ≥80.
  - **Sampling:** the model card recommends thinking-mode sampling (temperature 1.0, top_p 0.95, top_k 20), not greedy decoding. The 32k recommended-sampling re-run is the fair follow-up for both new models.
- **Bonsai 2.5 MTP** (`Q2_0-mtp.gguf`, embedded draft head): upstream `--spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-p-min 0` on b12804, 3 greedy prompts.
  - **Without MTP:** 22.7 tok/s.
  - **With MTP:** **47.1 tok/s (+107%)**, with 69% of drafts accepted. Draft length 2 gives 43.7 tok/s with 78% accepted.
  - **Effect on the table:** Bonsai 2.5 at 47 tok/s and 7.7 GB ranks with the fastest models in the efficiency tables. The benchmark row above is without MTP.
- **32k re-run with recommended sampling** (only the 14 answers that hit the 8k cap; `rerun_pairs_round3.json`; graded in `grades_rerun32main.jsonl`). Presets come from the model cards: Inkling temperature 1.0, top_p 1.0 (its `generation_config`); Bonsai 2.5 temperature 1.0, top_p 0.95, top_k 20, min_p 0.
  - **Inkling:** all 5 now finish, each in 1–3k tokens, so its 8k failures were greedy-decoding loops. Scores: FIN10 85, PRG08 100, PLN03 100, PLN09 100, KNW05 100. **Intel 90.6 → 97.2.**
  - **Bonsai 2.5:** 8 of 9 now finish, using 2.5k–21k tokens. PLN10 still hits 32k. Scores: FIN01 100, FIN02 100, FIN10 90, PLN01 95, PLN07 95, MKT05 90, MKT10 95, KNW05 95. **Intel 86.3 → 96.6.**
  - **Caveat (as for the earlier re-runs):** only the answers that went over budget were re-run, so these scores mix greedy and sampled answers, with one sample each.
  - **Bonsai 2.5 overall:** 96.6 with Code+Logic 100, from a 7.7 GB file at 47 tok/s with MTP. That makes it the strongest model per GB in the library.
