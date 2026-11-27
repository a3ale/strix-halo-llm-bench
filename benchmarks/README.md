# Measured benchmark of the Lemonade model library

Measured speed and graded answer quality for every chat model on the local Lemonade server
(Lemonade 2026.40, llama.cpp Vulkan, Strix Halo). This replaces the *estimated* numbers in
`../data/models.json` with numbers measured on this machine. Run 2026-09-27 → 2026-10-02.

- **Full report:** [REPORT.md](REPORT.md)
- **Shareable page:** [site/index.html](site/index.html). It is self-contained apart from Google Fonts.
- **Data:** [results/summary.csv](results/summary.csv), [summary_hard.csv](results/summary_hard.csv), [summary_rerun32.csv](results/summary_rerun32.csv)

## What was run

| Set | Questions | Models | Settings | Raw output |
|---|---|---|---|---|
| Main | 70: 10 each in finance, programming, math, logic, marketing, planning, knowledge (`questions.json`) | 56 tested, 13 failed to load | 8,192 output tokens, temperature 0 | `results/raw.jsonl` |
| Hard | 21: 8 coding, 5 logic, 8 fixed-income risk from cash flows (`questions_hard.json`) | 35 (top models + every base/uncensored pair) | ctx 32,768, 16,384 output, temperature 0 | `results/raw_hard.jsonl` |
| Re-run hard | the 155 hard answers that hit the cap or timed out (`rerun_pairs.json`) | 25 | ctx 49,152, 32,768 output, recommended sampling | `results/raw_rerun32.jsonl` |
| Re-run main | the 42 main-set cut-offs of Qwen3.8-27B (two builds), the Qwen3.8-Flash-Next pair, Inkling 2 Mini and Ternary-Bonsai-2.5 (`rerun_pairs_main*.json`, `rerun_pairs_round3.json`) | 6 | same as above | `results/raw_rerun32main.jsonl` |

Every answer (4,852 in total) was graded 1–100 by Claude against the rubric anchors stored with each question.
Expected numeric answers were verified in Python before the runs.
The coding answers for HCD03 (blocking queue), HCD04 (expression parser) and HCD07 (Dijkstra) were also executed against test cases.

## Scores

- **Perf index (0–100):** decode tok/s on a log scale from 5 to 150 (50%), TTFT from 10 s down to 0.05 s (25%), cold load time from 180 s down to 1 s (25%).
- **Summary:** 0.7 × Intelligence + 0.3 × Perf.
- **Practical:** 0.7 × (Programming + Logic) + 0.3 × Perf.
- **Efficiency:** 0.6 × Intelligence + 0.25 × time score (median s/answer, log 5 → 300 s) + 0.15 × size score (median tokens, log 150 → 6000).
- **Truncated answers:** score 5 with no final answer and 10 when cut off mid-answer. Any answer that hit the cap is capped at 20.
- **Over-budget classification** (`truncation.py`):
  - **loop:** verbatim repetition;
  - **cycling:** re-checking the same thing without progress;
  - **budget:** still progressing when cut off.

## Key results (snapshot 2026-10-02)

- **Summary leaders:** gemma-4-E4B 86.0, LFM2-24B 85.8, Qwen3-Coder-30B 85.7, Qwen3-4B 85.4.
- **Highest intelligence:** gemma-4-31B 98.1, gpt-oss-120b 97.9, gemma-4-26B-A4B 97.9.
- **Hard coding + logic:** Qwen3-Coder-Next 99.7, gpt-oss-120b 99.0, Muse-30B 98.8.
- **Fixed income:** gemma-4-31B 97.5, gemma-4-26B 96.2.
- **Greedy decoding causes repetition loops.** With recommended sampling and a 32k budget, 93 of the 136 over-budget hard answers finished, and Qwen-family thinking models gained 20–36 points.
- **Qwen3.8-27B over-deliberates.** At 8k its intelligence is 87; at 32k it is 96–98, ahead of Qwen3.6-27B at 95.5.
- **Uncensored variants keep their coding and logic but lose factual accuracy.** The worst is Qwen3.5-9B at −10. gemma-31B heretic and Ornith-35B abliterated show no loss.

## Running it

Lemonade must be listening on `http://127.0.0.1:13305` (use the IP; `localhost` adds about 2 s per request). Use Python 3.13, stdlib only.

```sh
python run_bench.py --list                                    # models the server offers
python -u run_bench.py                                        # main set, resumable (skips done pairs)
python -u run_bench.py --tag hard --ctx 32768 --max-tokens 16384 --timeout 2400 --models-file hard_models_batch2.txt
python make_rerun_pairs.py                                    # over-budget hard answers -> rerun_pairs.json
python -u run_bench.py --tag rerun32 --qtag hard --ctx 49152 --max-tokens 32768 --timeout 4800 \
       --pairs-file rerun_pairs.json --sampling recommended
```

The `--tag` value selects the output files: `results/raw_<tag>.jsonl`, `grades_<tag>.jsonl` and `questions_<tag>.json`.
`run_chain*.ps1` chains the runs as detached jobs.

### Grading tools (set `BENCH_TAG` for non-main sets)

| Tool | Purpose |
|---|---|
| `grade_batch.py [--status]` | Ungraded answers per question, with regex key hints (`KEYS`) |
| `batchview.py --models A,B --q ID` | Compact side-by-side view of several models |
| `peek.py QID MODEL [REGEX]`, `tails.py` | Read one answer, or the ends of long answers |
| `add_grades.py [--auto-trunc] [--force]` | Append `QID\|model\|score\|note` lines from stdin |
| `bgrade.py` | The same, using short model aliases from a batch file |
| `codetest.py HCD03\|HCD04\|HCD07` | Run model-written code against test cases |
| `truncation.py --tag X` | Classify answers that hit the cap as loop, cycling or budget |
| `uncensored.py` | Compare base and uncensored pairs (`uncensored_pairs.json`) and write `results/uncensored.md` |

### Reports

```sh
python report.py       # REPORT.md + results/summary*.csv (appends report_notes.md)
python build_site.py   # site/index.html (self-hosting) + site/artifact.html, from site_template.html
```

## Caveats

- One sample per question. Subjective items carry roughly ±5 points of grading noise.
- One LLM grader with no human spot-check yet.
- The re-runs replaced only the over-budget answers, so the 32k scores mix greedy and sampled answers.
- Load times are cold loads; the OS file cache makes repeated loads faster.
- Not covered: tool calling, long-context retrieval, structured output, multi-turn chat, concurrency.
