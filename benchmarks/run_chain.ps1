# Hard set on batch-1 models, then resume the main benchmark.
Set-Location D:\LLM-research\benchmarks
python -u run_bench.py --tag hard --ctx 32768 --max-tokens 16384 --timeout 2400 --models-file hard_models_batch1.txt *>> results\stdout_hard.txt
python -u run_bench.py *>> results\stdout.txt
