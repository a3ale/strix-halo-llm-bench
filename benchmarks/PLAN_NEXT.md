# Remaining steps (in order)

> **Status 2026-10-02: all steps below are complete.** Results are in REPORT.md and site/index.html. This file is kept as the run log.

1. **Main run** (in progress, `run_bench.py`, `results/progress.log`): 65 models × 70 questions. Grade in batches of 6 as models finish.
2. **Hard set, batch 2** (after main run is fully graded): pick the top ~8 larger models by main-set Intelligence, plus the uncensored/base pairs among the large models (see `uncensored_pairs.json`). Write them to `hard_models_batch2.txt` and run:
   `python -u run_bench.py --tag hard --ctx 32768 --max-tokens 16384 --timeout 2400 --models-file hard_models_batch2.txt`
   Grade with `BENCH_TAG=hard` (code tests: `python codetest.py HCD03|HCD04|HCD07`).
3. **LAST STEP — 32k re-run of truncated hard answers** (user request, 2026-09-29):
   - `python make_rerun_pairs.py` (regenerates `rerun_pairs.json` from `raw_hard.jsonl`, now including batch 2)
   - `python -u run_bench.py --tag rerun32 --qtag hard --ctx 49152 --max-tokens 32768 --timeout 4800 --pairs-file rerun_pairs.json --sampling recommended`
   - **Uses recommended per-family sampling** (`sampling_presets.json`, agreed with user 2026-09-29) instead of temperature 0, because greedy decoding causes the repetition loops found by `truncation.py`. Each raw row records the `sampling` used. Verify on the first rows that top_k/min_p are accepted (no HTTP error) and that answers differ from greedy.
   - Report as a separate "recommended settings, 32k budget" result; also run `python truncation.py --tag rerun32` to see how many loops remain.
   - **Also (user request 2026-09-30): Qwen3.8's cut-off MAIN-set answers** (15 pairs, both Qwen3.8-27B builds, mostly "budget" truncations = over-deliberation, not loops):
     `python -u run_bench.py --tag rerun32main --qtag main --ctx 49152 --max-tokens 32768 --timeout 4800 --pairs-file rerun_pairs_main.json --sampling recommended`
     Grade with `BENCH_TAG=rerun32main` (questions file `questions_rerun32main.json` = main questions). Report next to the 8k results to show whether Qwen3.8 closes the gap to Qwen3.6-27B with more budget.
   - Output: `results/raw_rerun32.jsonl`. Grade with `BENCH_TAG=rerun32` using the same rubric (questions file: `questions_hard.json`; copy it to `questions_rerun32.json` for the grading tools), then report both "16k" and "32k budget" hard scores.

---

# Round 2: Qwen3.8-Flash-Next and the Strata engine (started 2026-10-24)

**Hardware correction:** the box has 96 GB of RAM (8×12 GB), not 128. Windows lets the GPU address about 76 GB (0.3 GB dedicated + 76.1 GB shared).

**Stack updated on 2026-10-24:**
- Lemonade 2026.43.3 (stable)
- llama.cpp Vulkan b11856 (includes upstream qwen4exp MTP, QSA and PLE work)
- llama.cpp ROCm b1354
- AMD driver 32.0.32015.7029 (2026-10-18)

**Model:** ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF:IQ3_S (78.7 GB), pulled into d:\HF_models as `Qwen3.8-Flash-Next-GSQ-RCO-GGUF-IQ3_S`.

1. **Lemonade, same protocol as the other models:**
   - main set: 8k, temperature 0;
   - hard set: ctx 32768, 16k output;
   - 32k re-run of the over-budget answers with recommended sampling.
   - Check the load log for GPU buffer sizes and confirm the output is coherent before the full run.
2. **Strata** (after step 1; Windows HIP build, untested on Strix Halo by its maintainers):
   - Run the ROCm sanity test first.
   - Run the IQ3_S file, then 3–5 Flash-Next variants that fit in 96 GB: IQ3_XXS, Swift 1.5, Gyro, Coder, and maybe Qwen3.6-35B-A3B.
   - Use the same questions. Point run_bench at Strata through a base-URL switch.
   - Compare each variant with Lemonade on the same file where possible.
3. Grade, run `report.py` and `build_site.py`, then republish the artifact and push to Pages.
4. **Uncensored pair (user request 2026-10-24):** SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF:IQ3_S (83.9 GB), the same GSQ-RCO IQ3_S recipe as the base model.
   - Run it with the same protocol as the base model, then add it to `uncensored_pairs.json`.
   - The repo also ships Strata files, so it can join the Strata round.
5. **NPU track (user request 2026-10-24):** `run_chain_npu.ps1`, `--tag npu --include-npu`, five FLM models (`npu_models.txt`), each compared with its GPU GGUF.
   - Pause it while the GPU runs Flash-Next. The runner resumes where it left off.

**Update 2026-10-25 (night):**
- **Strata is parked** at the user's decision, with no BIOS changes. On Windows it fails to load with "cannot pin ... nor place it in VRAM" because only 0.3 GB of dedicated VRAM is carved out. Details are in the memory notes.
- **MTP in Lemonade works.** Upstream `--spec-type draft-mtp` uses SC117's `mtp-Qwen3.8-Flash-Next-Q4_0.gguf`. Lemonade adds it automatically for models registered with a draft checkpoint, and `-md` can't be passed in `llamacpp_args`. The first test gave 28–35 tok/s against 21 without MTP.
- `mtp_sweep.py` measures draft settings and writes `results/mtp_sweep.jsonl`.
- **Overnight queue:** the MTP sweep, then `run_chain_flashnext.ps1` (base hard set, then the abliterated main and hard sets, then the re-runs), then the MTP speed comparison for both models.
- The abliterated model loads with MTP, so its benchmark speeds are MTP speeds. Answers are identical under greedy decoding. The base model runs without MTP, which keeps it comparable with the existing table.
