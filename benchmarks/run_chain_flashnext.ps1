# Qwen3.8-Flash-Next (ISTA IQ3_S) + abliterated (SC117 IQ3_S): same protocol as the rest of the table.
# main (8k, greedy) -> hard (32k ctx, 16k out, greedy) -> 32k re-run of over-budget answers (recommended sampling).
Set-Location D:\LLM-research\benchmarks
$env:PYTHONIOENCODING = "utf-8"
$base = "Qwen3.8-Flash-Next-GSQ-RCO-GGUF-IQ3_S"
$abl  = "Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF-IQ3_S"

python -u run_bench.py --models $base *>> results\stdout_flashnext.txt
python -u run_bench.py --tag hard --ctx 32768 --max-tokens 16384 --timeout 2400 --models $base *>> results\stdout_flashnext.txt

# wait for the abliterated download to be registered in Lemonade
while (-not ((Invoke-RestMethod http://127.0.0.1:13305/api/v1/models).data.id -contains $abl)) { Start-Sleep 60 }
python -u run_bench.py --models $abl *>> results\stdout_flashnext.txt
python -u run_bench.py --tag hard --ctx 32768 --max-tokens 16384 --timeout 2400 --models $abl *>> results\stdout_flashnext.txt

python make_rerun_pairs.py *>> results\stdout_flashnext.txt
# pairs already in raw_rerun32.jsonl are skipped, so only the new models' cut-offs run
python -u run_bench.py --tag rerun32 --qtag hard --ctx 49152 --max-tokens 32768 --timeout 4800 --pairs-file rerun_pairs.json --sampling recommended *>> results\stdout_flashnext.txt

# main-set cut-offs too, as was done for Qwen3.8-27B
python -c "import json; ms={'$base','$abl'}; rows=[json.loads(l) for l in open('results/raw.jsonl',encoding='utf-8')]; p=sorted({(r['model'],r['qid']) for r in rows if r['model'] in ms and (r.get('finish_reason')=='length' or r.get('timed_out'))}); json.dump([list(x) for x in p],open('rerun_pairs_main_flashnext.json','w'),indent=0); print(len(p),'main pairs')" *>> results\stdout_flashnext.txt
python -u run_bench.py --tag rerun32main --qtag main --ctx 49152 --max-tokens 32768 --timeout 4800 --pairs-file rerun_pairs_main_flashnext.json --sampling recommended *>> results\stdout_flashnext.txt
