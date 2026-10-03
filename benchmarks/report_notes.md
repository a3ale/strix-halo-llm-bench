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
