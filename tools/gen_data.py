#!/usr/bin/env python3
"""
gen_data.py  -  Source of truth for the local model catalog.

Holds the full dataset (kept + removed models) and writes:
  ../data/models.json   (structured, for programmatic use)
  ../data/models.csv    (flat, for spreadsheets / pandas)

Field notes
-----------
intelligence_aa_index : Artificial Analysis Intelligence Index (0-65 scale,
    higher = smarter) where the model is benchmarked there; otherwise an
    estimate from the base model (intelligence_estimated = True). null = a
    task-specific model not on the index (e.g. an OCR model).
decode_tps_strixhalo_q4 : estimated *generation* speed (tokens/sec) on a
    Ryzen AI MAX+ 395 / Radeon 8060S at Q4_K_M. Memory-bandwidth-bound, so it
    tracks ACTIVE parameters, not total. Ballpark only.
architecture : dense | MoE | hybrid. For MoE, active << total.
"""
import json, csv, os

# name, maker, total_b, active_b, size_gb, intel, est, tps, tools, caps, status, note
ROWS = [
 ("Qwen3.6-27B","Alibaba",27.8,27.8,16.28,46,False,9,"Native",["reasoning","tools"],"kept","Smartest dense model that runs comfortably on one GPU - 46 index in ~16 GB. Default quality pick."),
 ("Qwen3.6-35B-A3B","Alibaba",36,3,20.55,43,False,60,"Native",["reasoning","tools"],"kept","Efficiency sweet spot: sparse 36B, only 3B active - fast and cheap while staying genuinely smart."),
 ("Qwen3.6-35B-A3B-Uncensored","community",36,3,20.55,43,True,60,"Native",["uncensored","tools"],"kept","Decensored (HauhauCS) fine-tune of Qwen3.6 35B-A3B. Guardrails stripped, same base ability."),
 ("Qwen3.5-9B","Alibaba",9.65,9.65,6.10,32,False,26,"Native",["reasoning","tools"],"kept","Excellent smarts-per-GB - runs almost anywhere, native tool-calling. Great default small model."),
 ("MiMo-V2.5","Xiaomi",310,15,89.85,49,False,20,"Native",["reasoning","tools","big-load"],"kept","Single smartest model in the library, but ~90 GB to load. Decodes OK (15B active); needs serious memory."),
 ("gemma-4-31b-it-QAT","Google",30.7,30.7,17.56,39,False,9,"Limited",["vision","tools"],"kept","Best open multimodal generalist in the Gemma line, QAT 4-bit. Vision + text; tool-calling is template-based."),
 ("gemma-4-31b-it-uncensored-heretic","community",30.7,30.7,17.66,39,True,9,"Limited",["vision","uncensored"],"kept","Abliterated ('Heretic') Gemma 4 31B; refusals removed, same multimodal base."),
 ("gemma-4-26b-A4B-it-QAT","Google",25.2,3.8,14.56,31,False,50,"Limited",["vision"],"kept","Sparse Gemma 4 (3.8B active), QAT 4-bit - efficient multimodal that decodes fast."),
 ("gemma-4-12b-it-QAT","Google",12,12,6.66,29,False,18,"Limited",["vision","tools"],"kept","Mid Gemma 4, QAT 4-bit. Capable multimodal generalist in a ~7 GB file."),
 ("gpt-oss-120b","OpenAI",117,5.1,59.03,33,False,40,"Native",["reasoning","tools","big-load"],"kept","OpenAI open 120B MoE - strong reasoning + native tools, only 5B active so decodes fast. 59 GB to load."),
 ("gpt-oss-20b","OpenAI",21,3.6,11.28,24,False,50,"Native",["reasoning","tools"],"kept","OpenAI open 20B MoE; fast, tool-capable, fits a modest GPU. Practical agent workhorse."),
 ("GLM-4.7-Flash","Z.ai",31.2,3,16.89,30,False,58,"Native",["reasoning","tools"],"kept","Fast GLM-4.7 MoE - agent-grade tool use at 3B active. Good for tool/agent loops."),
 ("nemotron-3-nano-omni-30b-a3b","NVIDIA",31.6,3,24.31,21,False,58,"Good",["vision","audio","reasoning"],"kept","Omni Nano: text + image + audio in, 3B active, reasoning-tuned. The only audio-input model here."),
 ("Qwen3-Coder-30B-A3B-Instruct","Alibaba",30.5,3.3,17.35,30,True,58,"Native",["code","tools"],"kept","Go-to local coding MoE - 3B active means fast, built for agentic/tool-driven code editing."),
 ("Qwen3-30B-A3B-Instruct-2507","Alibaba",30.5,3.3,17.29,26,True,58,"Native",["reasoning","tools"],"kept","Qwen3 30B-A3B (Jul 2025 refresh) - fast general MoE with strong tools; precursor to Qwen3.5/3.6."),
 ("Qwen3-4B-Instruct-2507","Alibaba",4,4,2.33,15,True,48,"Good",["tools"],"kept","Tiny Qwen3 4B (2507) - capable little instruct model with tool support, fits anywhere."),
 ("rnj-1-instruct","Essential AI",8.3,8.3,4.76,22,True,27,"Native",["code","tools"],"kept","Essential AI from-scratch 8.3B code/STEM/agentic model - excellent tool-calling (BFCL), 32K ctx, Apache-2.0."),
 ("Phi-4-reasoning-plus","Microsoft",14,14,8.43,22,True,17,"Limited",["reasoning"],"kept","Microsoft 14B reasoning+ - punches above its size on math/science, weaker on broad world knowledge."),
 ("Olmo-3-32B-Think","Ai2",32,32,18.14,24,True,8.5,"Limited",["reasoning"],"kept","Ai2 fully-open (data + code + weights) 32B reasoner - transparency-first; solid CoT."),
 ("Seed-OSS-36B-Instruct","ByteDance",36.2,36.2,20.27,25,False,7.5,"Good",["reasoning","tools","long-ctx"],"kept","ByteDance Seed 36B - 512K context and configurable thinking budget. Long-context all-rounder."),
 ("DeepSeek-R1-0528-Qwen3-8B","DeepSeek",8,8,4.68,24,True,28,"Limited",["reasoning"],"kept","R1 reasoning distilled into Qwen3-8B - punchy math/logic for an 8B; reasoning-first, not tool-first."),
 ("Qwimi3.5-9B-Kimik2.6-Opus-Distill","community",9.65,9.65,5.38,32,True,28,"Good",["reasoning","tools"],"kept","Qwen3.5-9B distilled on Kimi K2.6 / Opus reasoning traces, with multi-token prediction for faster decode."),
 ("Qwen3-VL-8B-Instruct","Alibaba",8,8,5.76,20,True,28,"Good",["vision","tools"],"kept","Qwen3-VL 8B - capable compact vision-language model with tool support; image+text on a small GPU."),
 ("Qwen3-VL-4B-Instruct","Alibaba",4,4,3.10,15,True,48,"Good",["vision","tools"],"kept","Tiny Qwen3 vision-language - image + text with tools, edge-friendly."),
 ("GLM-4.6V-Flash","Z.ai",9,9,7.41,18,True,26,"Good",["vision","tools"],"kept","Zhipu compact vision-language Flash model - quick image understanding on modest hardware."),
 ("olmOCR-2-7B-1025","Ai2",7,7,5.62,None,False,30,"No",["vision","ocr"],"kept","Document-OCR specialist (not a chat model) - converts PDFs/scans to clean Markdown. Extraction, not conversation."),
 ("gemma-4-E4B-it","Google",4,4,5.89,19,False,45,"Limited",["vision","edge"],"kept","Gemma 4 edge (E4B) - efficient small multimodal for on-device use."),
 ("Gemma-4-E4B-Uncensored","community",4,4,5.89,19,True,45,"Limited",["uncensored","edge"],"kept","Aggressively decensored (HauhauCS) Gemma 4 E4B fine-tune."),
 ("gemma-4-E2B-it","Google",2,2,4.11,15,False,80,"Limited",["vision","edge"],"kept","Gemma 4 nano (E2B) - phone-class multimodal, smallest of the Gemma 4 line."),
 ("Magistral-Small-2509","Mistral",24,24,14.17,18,False,11,"Good",["reasoning","tools"],"kept","Mistral small reasoning model - chain-of-thought on a 24B base, decent tool use."),
 ("Ministral-3-14B-Reasoning","Mistral",14,14,8.49,16,True,17,"Good",["reasoning","tools"],"kept","Mistral 14B reasoning build - compact CoT and solid tool-calling."),
 ("Ministral-3-3B-Instruct","Mistral",3,3,2.78,11,False,55,"Good",["tools","edge"],"kept","Mistral 3B - small, fast, surprisingly tool-capable for edge agents."),
 ("Phi-4-mini-reasoning","Microsoft",3.8,3.8,2.32,12,True,50,"Limited",["reasoning","edge"],"kept","Microsoft 3.8B math-reasoning mini - strong GSM8K/MATH for its size, narrow otherwise."),
 ("granite-4.0-h-tiny","IBM",7,2,3.94,9,True,70,"Good",["tools","long-ctx","edge"],"kept","IBM Granite 4.0 hybrid (Mamba+MoE) tiny - enterprise RAG/tool tasks at very low RAM; SSM makes it quick."),
 ("LFM2.5-1.2B-Instruct","Liquid AI",1.2,1.2,1.16,8,True,95,"Limited",["edge"],"kept","Liquid AI 1.2B - ultra-light, built for on-device/edge speed."),
 ("LFM2 (group)","Liquid AI",1,1,0,8,True,None,"Limited",["edge"],"kept","Collapsed folder - Liquid AI LFM2 edge models (hybrid-conv architecture, very fast on CPU/edge)."),
 # ---- removed ----
 ("Qwen3.5-35B-A3B","Alibaba",36,3,20.56,37,False,60,"Native",["reasoning","tools"],"removed","Superseded by Qwen3.6-35B-A3B - same size & speed, +6 smarter."),
 ("gemma-4-31b-it","Google",30.7,30.7,18.52,39,False,9,"Limited",["vision","tools"],"removed","Duplicate of the QAT build kept (QAT holds quality better at 4-bit)."),
 ("gemma-4-26b-A4B-it","Google",25.2,3.8,16.76,31,False,50,"Limited",["vision"],"removed","Duplicate of the QAT build kept."),
 ("NVIDIA-Nemotron-3-Super-120B-A12B","NVIDIA",120.6,12.7,80.14,36,False,24,"Native",["reasoning","tools","big-load"],"removed","80 GB for index 36 - Qwen3.6-27B is smarter in 16 GB."),
 ("NVIDIA-Nemotron-3-Nano-30B-A3B","NVIDIA",31.6,3,22.83,24,False,60,"Good",["reasoning","tools","long-ctx"],"removed","Overlapped Qwen3.6-35B-A3B (smarter, same speed class)."),
 ("NVIDIA-Nemotron-3-Nano-4B","NVIDIA",4,4,2.64,15,False,48,"Good",["tools"],"removed","Redundant tiny model."),
 ("Qwen3-Coder-Next","Alibaba",79.7,3,45.16,28,False,52,"Native",["code","tools"],"removed","45 GB and duplicated Qwen3-Coder-30B-A3B, which is smaller and faster."),
 ("Kimi-Dev-72B","Moonshot",72,72,32.12,28,True,4.5,"Good",["code","tools"],"removed","72B dense coder, slow (~4.5 t/s); coding covered by the Qwen3 coders."),
 ("Devstral-Small-2-24B-Instruct","Mistral",24,24,14.17,19,True,11,"Native",["code","tools"],"removed","Redundant coder."),
 ("gemma-3-27b-it-qat","Google",27,27,15.30,24,True,9,"Limited",["vision"],"removed","Previous-gen Gemma, beaten by the Gemma 4 models."),
 ("gemma-3-12b-it","Google",12,12,7.59,18,True,18,"Limited",["vision"],"removed","Superseded by Gemma 4 12B."),
 ("gemma-3-4b-it","Google",4,4,3.11,12,True,48,"Limited",["vision"],"removed","Superseded by the Gemma 4 E-series / 4B."),
 ("gemma-3n-E4B-it-text","Google",4,4,3.95,11,True,45,"Limited",["edge"],"removed","Superseded by Gemma 4 E4B."),
 ("Llama-3.3-70B-Instruct","Meta",70,70,39.60,14,False,4.5,"Native",["tools"],"removed","2024-era 70B, index 14 and slow (~4.5 t/s) - dominated on every axis."),
 ("Mistral-Nemo-Instruct-2407","Mistral",12,12,6.96,9,True,18,"Limited",["long-ctx"],"removed","2024 model, entry-level by today's bar."),
 ("Mistral-7B-Instruct-v0.3","Mistral",7,7,4.07,7,True,30,"Limited",["edge"],"removed","The classic 2024 Mistral 7B - superseded by Ministral 3."),
]

def arch(name, total, active):
    if "granite" in name.lower():
        return "hybrid (Mamba+MoE)"
    return "dense" if abs(total - active) < 1e-6 else "MoE"

records = []
for (name, maker, total, active, gb, intel, est, tps, tools, caps, status, note) in ROWS:
    records.append({
        "name": name,
        "maker": maker,
        "architecture": arch(name, total, active),
        "params_total_b": total,
        "params_active_b": active,
        "size_gb_q4": gb if gb else None,
        "intelligence_aa_index": intel,
        "intelligence_estimated": est,
        "decode_tps_strixhalo_q4": tps,
        "tool_calling": tools,
        "capabilities": caps,
        "status": status,
        "notes": note,
    })

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.normpath(os.path.join(here, "..", "data"))
os.makedirs(out, exist_ok=True)

with open(os.path.join(out, "models.json"), "w") as f:
    json.dump({
        "meta": {
            "intelligence_metric": "Artificial Analysis Intelligence Index (~mid-2026 snapshot)",
            "speed_metric": "estimated decode tokens/sec on Ryzen AI MAX+ 395 / Radeon 8060S @ Q4_K_M",
            "speed_note": "memory-bandwidth-bound; tracks active params, not total; ballpark only",
            "kept": sum(1 for r in records if r["status"] == "kept"),
            "removed": sum(1 for r in records if r["status"] == "removed"),
        },
        "models": records,
    }, f, indent=2)

with open(os.path.join(out, "models.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name","maker","architecture","params_total_b","params_active_b",
                "size_gb_q4","intelligence_aa_index","intelligence_estimated",
                "decode_tps_strixhalo_q4","tool_calling","capabilities","status","notes"])
    for r in records:
        w.writerow([r["name"], r["maker"], r["architecture"], r["params_total_b"],
                    r["params_active_b"], r["size_gb_q4"], r["intelligence_aa_index"],
                    r["intelligence_estimated"], r["decode_tps_strixhalo_q4"],
                    r["tool_calling"], ";".join(r["capabilities"]), r["status"], r["notes"]])

print(f"wrote {len(records)} models -> data/models.json + data/models.csv")
