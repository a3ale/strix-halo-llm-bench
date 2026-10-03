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
