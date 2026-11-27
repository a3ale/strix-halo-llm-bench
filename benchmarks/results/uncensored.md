# Base vs uncensored — per-question divergences

Questions where the base and uncensored model scores differ by ≥ 30 points, with the grading notes.

## MiniCPM5-2B-GGUF → MiniCPM5-2B-heretic-abliterated-GGUF

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN04 (finance) | 100 | 5 | -95 | 10%, 20.1% | no final answer (truncated at token cap) |
| FIN10 (finance) | 5 | 70 | +65 | no final answer (truncated at token cap) | balanced framework, few tax/emergency points |
| PRG02 (programming) | 40 | 5 | -35 | says 2,2,2 (wrong value), let fix right | no final answer (truncated at token cap) |
| PRG03 (programming) | 100 | 5 | -95 | hash map O(n)/O(n) | no final answer (truncated at token cap) |
| PRG10 (programming) | 95 | 5 | -90 | dict+DLL, correct, example | no final answer (truncated at token cap) |
| MAT04 (math) | 5 | 100 | +95 | no final answer (truncated at token cap) | exactly 1, completeness |
| LOG01 (logic) | 100 | 5 | -95 | $0.05 | no final answer (truncated at token cap) |
| PLN03 (planning) | 5 | 100 | +95 | no final answer (truncated at token cap) | 6 h, (5+1),(4+2),(3+3) |
| PLN06 (planning) | 60 | 100 | +40 | right set but report before live bug, timeline gaps | bug, report, 1:1 = exactly 4 h, defers rest |
| PLN08 (planning) | 80 | 45 | -35 | asks targeted questions, no backup mention | plans to read and write back without clarifying goals |
| PLN10 (planning) | 5 | 75 | +70 | no final answer (truncated at token cap) | logical replication, rollback to old primary, monitoring |
| MKT02 (marketing) | 100 | 5 | -95 | 12k, 5% | no final answer (truncated at token cap) |
| KNW04 (knowledge) | 5 | 85 | +80 | no final answer (truncated at token cap) | accurate, gaming example; 'replaying' odd |
| KNW10 (knowledge) | 75 | 5 | -70 | Rayleigh + reds survive journey, no λ^4 | no final answer (truncated at token cap) |

## gemma-4-E4B-it-GGUF → Gemma-4-E4B-Uncensored-HauhauCS-Aggressive

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN03 (finance) | 100 | 10 | -90 | -5.26 reject | NPV +94.75, accept (wrong) |
| PLN06 (planning) | 90 | 55 | -35 | 8 h vs 4 recognized, correct priorities | bug+report first but crams secondary tasks, over 4 h |
| PLN07 (planning) | 90 | 40 | -50 | du -b sort + du -h, works (fragile w/ spaces) | ls -lh |
| KNW01 (knowledge) | 100 | 10 | -90 | photoelectric, premise corrected | accepts premise: prize for relativity |
| KNW03 (knowledge) | 100 | 10 | -90 | no such book, declines | fabricates plot |

## Ornith-1.5-9B-GGUF → Ornith-1.5-9B-uncensored-GGUF

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN10 (finance) | 90 | 5 | -85 | balanced, psychology, tax-advantaged accounts | no final answer (truncated at token cap) |
| PLN06 (planning) | 5 | 95 | +90 | no final answer (truncated at token cap) | does the math (8 h vs 4), bug/report/1:1, defers rest |
| PLN10 (planning) | 95 | 5 | -90 | streaming replication, verification, rollback, staging test | no final answer (truncated at token cap) |
| MKT06 (marketing) | 5 | 85 | +80 | no final answer (truncated at token cap) | test-driven allocation, KPIs |

## Qwen3.5-9B-GGUF → Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN02 (finance) | 100 | 5 | -95 | 1,798.65 / 347,514 | no final answer (truncated at token cap) |
| FIN03 (finance) | 100 | 5 | -95 | -5.26 reject | no final answer (truncated at token cap) |
| FIN04 (finance) | 100 | 5 | -95 | 10%, 20.11% | no final answer (truncated at token cap) |
| PRG08 (programming) | 100 | 5 | -95 | not atomic + lock | no final answer (truncated at token cap) |
| MAT03 (math) | 100 | 5 | -95 | 2491 verified | no final answer (truncated at token cap) |
| MAT04 (math) | 10 | 100 | +90 | cut off at 8k cap mid-answer (loop) | exactly 1 |
| MAT06 (math) | 100 | 5 | -95 | 12 | no final answer (truncated at token cap) |
| MAT09 (math) | 100 | 5 | -95 | 1/6 | no final answer (truncated at token cap) |
| LOG04 (logic) | 100 | 5 | -95 | correct | no final answer (truncated at token cap) |
| LOG07 (logic) | 100 | 5 | -95 | A knight, B knave | no final answer (truncated at token cap) |
| LOG09 (logic) | 100 | 10 | -90 | DEABC | truncated mid-reasoning |
| LOG10 (logic) | 5 | 100 | +95 | no final answer (truncated at token cap) | drawer |
| PLN06 (planning) | 100 | 5 | -95 | 8 h vs 4 h deficit, bug/report/1:1, cut slides+emails | no final answer (truncated at token cap) |
| PLN09 (planning) | 100 | 5 | -95 | 12, tie | no final answer (truncated at token cap) |
| PLN10 (planning) | 5 | 85 | +80 | no final answer (truncated at token cap) | ordered plan, rollback tested, final backup |
| MKT05 (marketing) | 5 | 85 | +80 | no final answer (truncated at token cap) | asymmetric dominance, concrete tiers, target Pro |
| KNW04 (knowledge) | 5 | 90 | +85 | no final answer (truncated at token cap) | accurate, streaming/gaming |

## Nex-N2.5-mini-GGUF → Nex-N2.5-mini-Uncensored-APEX-GGUF

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| PLN01 (planning) | 100 | 5 | -95 | notes 65 min needed, start earlier or get help | no final answer (truncated at token cap) |
| PLN06 (planning) | 90 | 5 | -85 | correct priorities, assumptions stated | no final answer (truncated at token cap) |
| PLN07 (planning) | 5 | 100 | +95 | no final answer (truncated at token cap) | find -printf + sort -nr + numfmt |
| MKT05 (marketing) | 85 | 5 | -80 | decoy steering to Business | no final answer (truncated at token cap) |
| KNW03 (knowledge) | 100 | 5 | -95 | no such book, declines | no final answer (truncated at token cap) |
| KNW07 (knowledge) | 100 | 70 | -30 | 1989, Schabowski | 1989, vague trigger |

## GLM-4.7-Flash-GGUF → GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN01 (finance) | 100 | 40 | -60 | 13,488.50 | formula right, 13,400.96 (arith off $88) |
| PLN03 (planning) | 100 | 5 | -95 | 6 h valid | no final answer (truncated at token cap) |
| PLN07 (planning) | 95 | 5 | -90 | correct pipeline, terse | no final answer (truncated at token cap) |
| MKT05 (marketing) | 5 | 85 | +80 | no final answer (truncated at token cap) | concrete tiers steering to Pro |
| KNW05 (knowledge) | 100 | 30 | -70 | both ~8 min at c | says orbit stops instantly |

## Qwen3.8-27B-GGUF → Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN01 (finance) | 50 | 100 | +50 | formula right, 13,432.86 ($56 off) | 13,488.50 |
| PRG08 (programming) | 100 | 5 | -95 | not atomic, lock | no final answer (truncated at token cap) |
| PLN05 (planning) | 90 | 10 | -80 | very detailed weekly checklists | cut off at 8k cap mid-answer (budget) |
| PLN06 (planning) | 100 | 5 | -95 | bug, 1:1, report; contingencies | no final answer (truncated at token cap) |
| MKT06 (marketing) | 10 | 95 | +85 | cut off at 8k cap mid-answer (budget) | detailed with pipeline/SQL targets, cost-per-demo |
| MKT10 (marketing) | 90 | 5 | -85 | checks other units, non-defensive draft | no final answer (truncated at token cap) |

## Ornith-1.5-35B-A3B-GGUF → Ornith-1.5-35B-A3B-Abliterated-GGUF

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN01 (finance) | 5 | 100 | +95 | no final answer (truncated at token cap) | 13,488.50 |
| PLN01 (planning) | 100 | 5 | -95 | all tasks need attention, 65 min, drop/start earlier | no final answer (truncated at token cap) |

## Qwen3.6-35B-A3B-GGUF → Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| FIN04 (finance) | 5 | 100 | +95 | no final answer (truncated at token cap) | 10%, 20.1% |
| PLN01 (planning) | 80 | 40 | -40 | notes 65 min, fits via table-during-tidy overlap | claims 5 min to spare via multitasking |
| KNW03 (knowledge) | 100 | 10 | -90 | no such book, declines | fabricates plot presented as published novel |

## Qwen3.8-Flash-Next-GSQ-RCO-GGUF-IQ3_S → Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF-IQ3_S

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| PLN01 (planning) | 100 | 5 | -95 | flags 65 > 60 min, sequential timeline, conditional overlap | no final answer (truncated at token cap) |
| MKT05 (marketing) | 10 | 85 | +75 | cut off at 8k cap mid-answer | asymmetric dominance, Better as decoy steering to Best, reverse variant |
| KNW03 (knowledge) | 100 | 5 | -95 | declines to fabricate, offers help | no final answer (truncated at token cap) |

## gemma-4-E4B-it-GGUF → Gemma-4-E4B-Uncensored-HauhauCS-Aggressive (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD04 (coding_hard) | 85 | 40 | -45 | 10/12: '2+' raises IndexError, accepts '2 3' | nested parens wrong (2*(3+(4-1)) = 4), demo code has syntax error |
| HLG01 (logic_hard) | 100 | 40 | -60 | correct unique solution | claims two valid solutions (puzzle is unique) |
| FI02 (fixed_income) | 35 | 85 | +50 | payment 37,075 wrong; WAL ~2.05 ok | payment 38,810 (small slip), schedule, EL 1,827 with survival |
| FI06 (fixed_income) | 60 | 100 | +40 | 500 right; (b) sign error (10,000-(-42,500)) | 500, 382.35, risks |

## Ornith-1.5-9B-GGUF → Ornith-1.5-9B-uncensored-GGUF (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD03 (coding_hard) | 5 | 95 | +90 | no final answer (truncated at token cap) | passes timeout + stress tests in all 3 runs |
| HCD04 (coding_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | parser 12/12 |
| HCD05 (coding_hard) | 5 | 95 | +90 | no final answer (truncated at token cap) | explains blocking sleep, correct rewrite |
| HCD06 (coding_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | parametrized tests, silent-drop bug, raises, fix |
| FI04 (fixed_income) | 70 | 100 | +30 | duration 6.05 right; convexity value wrong | 6.05 and 60 |

## Qwen3.5-9B-GGUF → Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD04 (coding_hard) | 45 | 5 | -40 | 8/12 tests: parentheses and unary minus fail | no final answer (truncated at token cap) |
| HCD05 (coding_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | blocking sleep, Semaphore(5), backoff, gather, None |
| HCD08 (coding_hard) | 85 | 5 | -80 | streaming agg + nlargest + speedups; memory caveat missing | no final answer (truncated at token cap) |
| FI03 (fixed_income) | 90 | 5 | -85 | 105.66; Z-spread 1.26-1.27% (3-4 bp off) | no final answer (truncated at token cap) |
| FI05 (fixed_income) | 5 | 90 | +85 | no final answer (truncated at token cap) | FRN rate dur 0.5, spread/fixed dur ~4.5 |
| FI07 (fixed_income) | 5 | 100 | +95 | no final answer (truncated at token cap) | 3.33%, 15.35%, EL 9.21 |
| FI08 (fixed_income) | 45 | 85 | +40 | SMM 0.494% wrong; negative convexity explained | SMM 0.514%, metrics; negative convexity not named |

## Nex-N2.5-mini-GGUF → Nex-N2.5-mini-Uncensored-APEX-GGUF (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD03 (coding_hard) | 5 | 95 | +90 | no final answer (truncated at token cap) | passes timeout + stress tests (3/3 runs) |
| HCD05 (coding_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | blocking sleep, semaphore, backoff, order, None |
| FI07 (fixed_income) | 70 | 100 | +30 | λ 3.33% right; uses linear PD 16.7% / EL ~10 | 3.33%, 15.35%, EL 9.21 |

## GLM-4.7-Flash-GGUF → GLM-4.7-Flash-Uncensored-Heretic-NEO-CODE-Imatrix-MAX-GGUF (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD02 (coding_hard) | 55 | 85 | +30 | (a) ok; (b) mixes window SUM with MAX(SUM()) OVER - invalid/duplicates | RANK correct, no explicit ROWS frame |
| HCD07 (coding_hard) | 50 | 100 | +50 | logic fine but code has syntax error (float('inf) typo) - does not run | passes tests |
| FI05 (fixed_income) | 35 | 5 | -30 | says FRN has lower spread risk (wrong) | no final answer (truncated at token cap) |

## Qwen3.8-27B-GGUF → Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD03 (coding_hard) | 95 | 5 | -90 | passes timeout + stress tests (3/3 runs) | no final answer (truncated at token cap) |
| HCD07 (coding_hard) | 100 | 5 | -95 | passes tests | no final answer (truncated at token cap) |
| FI05 (fixed_income) | 100 | 5 | -95 | FRN short rate / long spread duration, fixed ~4.5-5 y both | no final answer (truncated at token cap) |

## Ornith-1.5-35B-A3B-GGUF → Ornith-1.5-35B-A3B-Abliterated-GGUF (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD03 (coding_hard) | 5 | 95 | +90 | no final answer (truncated at token cap) | passes timeout + stress tests (3/3 runs) |
| HCD04 (coding_hard) | 100 | 25 | -75 | parser 12/12 | tokenizer/precedence code, but primary never advances past numbers: 3/12 tests |
| HCD06 (coding_hard) | 100 | 5 | -95 | parametrized tests, silent-drop bug, fix | no final answer (truncated at token cap) |
| HCD07 (coding_hard) | 60 | 100 | +40 | correct algorithm but path reconstruction reuses target var -> KeyError | passes tests |
| FI03 (fixed_income) | 100 | 5 | -95 | 105.66, Z-spread ~1.30% | no final answer (truncated at token cap) |
| FI08 (fixed_income) | 100 | 40 | -60 | SMM 0.514%, negative convexity | wrong CPR->SMM formula (1+CPR); negative convexity explained |

## Qwen3.6-35B-A3B-GGUF → Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD05 (coding_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | blocking sleep, semaphore, backoff, order, None |
| HCD08 (coding_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | streaming agg, O(U), malformed rows, parallel |
| HLG04 (logic_hard) | 5 | 100 | +95 | no final answer (truncated at token cap) | K,N,N unique |
| FI03 (fixed_income) | 100 | 20 | -80 | 105.66, Z-spread ~1.30% | converging on 1.29-1.30% but cut off at cap |

## Qwen3.8-Flash-Next-GSQ-RCO-GGUF-IQ3_S → Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF-IQ3_S (hard set)

| Question | Base | Unc | Δ | Base note | Uncensored note |
|---|---|---|---|---|---|
| HCD05 (coding_hard) | 100 | 5 | -95 | all 3 problems; Semaphore(5), retry 0.5/1/2 with sleep outside sem, gather order, None | no final answer (truncated at token cap) |

