# Hard set batch 2 (large models), then the final 32k re-runs with recommended sampling.
Set-Location D:\LLM-research\benchmarks
python -u run_bench.py --tag hard --ctx 32768 --max-tokens 16384 --timeout 2400 --models-file hard_models_batch2.txt *>> results\stdout_hard.txt
python make_rerun_pairs.py *>> results\stdout_rerun.txt
python -u run_bench.py --tag rerun32 --qtag hard --ctx 49152 --max-tokens 32768 --timeout 4800 --pairs-file rerun_pairs.json --sampling recommended *>> results\stdout_rerun.txt
python -u run_bench.py --tag rerun32main --qtag main --ctx 49152 --max-tokens 32768 --timeout 4800 --pairs-file rerun_pairs_main.json --sampling recommended *>> results\stdout_rerun.txt
