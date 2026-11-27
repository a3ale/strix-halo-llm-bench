# NPU track (FastFlowLM): main set, same settings as the GPU run (8k output, temperature 0).
# Pull each model just before running it, smallest first, so runs start while the rest downloads.
Set-Location D:\LLM-research\benchmarks
$env:PYTHONIOENCODING = "utf-8"
foreach ($m in Get-Content npu_models.txt) {
    if (-not $m.Trim()) { continue }
    lemonade pull $m *>> results\stdout_npu_pull.txt
    python -u run_bench.py --tag npu --include-npu --models $m *>> results\stdout_npu.txt
}
