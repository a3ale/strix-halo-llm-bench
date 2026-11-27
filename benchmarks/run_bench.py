"""Sequential benchmark runner for a local Lemonade server.

For each chat model (ascending size): unload all -> timed load -> warm-up ->
70 questions streamed one at a time -> unload. Results are appended to JSONL
files so the run is resumable (completed model x question pairs are skipped).

Usage:
  python run_bench.py                 # full run
  python run_bench.py --models A,B --questions FIN01,MAT01   # subset / dry run
  python run_bench.py --list          # just print the model list
  python run_bench.py --base http://127.0.0.1:8080/v1 --external strata.IQ3_S --size-gb 83.6 --tag strata
                                      # a model already served by another engine (no load/unload)
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error
from datetime import datetime

BASE = "http://127.0.0.1:13305/api/v1"
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
RAW = os.path.join(RES, "raw.jsonl")
PERF = os.path.join(RES, "models_perf.jsonl")
LOG = os.path.join(RES, "progress.log")
QFILE = os.path.join(HERE, "questions.json")

CTX_SIZE = 16384
MAX_TOKENS = 8192
REQ_TIMEOUT = 25 * 60      # total seconds per question
LOAD_TIMEOUT = 15 * 60
SEED = 42

# Non-text-chat models (ASR / TTS / image / upscaling)
EXCLUDE_RECIPES = {"whispercpp", "sd-cpp", "kokoro", "moonshine", "flm"}
EXCLUDE_PATTERNS = [r"ASR", r"asr", r"Whisper", r"whisper", r"Moonshine", r"kokoro",
                    r"Flux", r"Z-Image", r"RealESRGAN"]


def log(msg):
    line = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def http(method, path, body=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def append(path, obj):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")
        f.flush()


def read_jsonl(path):
    if not os.path.exists(path):
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return out


def model_list():
    data = http("GET", "/models")["data"]
    keep = []
    for m in data:
        labels = m.get("labels") or []
        if "chat" not in labels or m.get("recipe") in EXCLUDE_RECIPES:
            continue
        if any(re.search(p, m["id"]) for p in EXCLUDE_PATTERNS):
            continue
        keep.append({"id": m["id"], "size_gb": m.get("size"), "recipe": m.get("recipe"),
                     "labels": labels, "checkpoint": m.get("checkpoint")})
    keep.sort(key=lambda m: (m["size_gb"] or 0))
    return keep


EXTERNAL = False   # True when the model is served by another engine (no /load, /unload, /health)


def unload_all():
    if EXTERNAL:
        return True
    try:
        http("POST", "/unload", {}, timeout=120)
    except Exception as e:
        log(f"unload error: {e}")
    for _ in range(60):
        try:
            if not http("GET", "/health").get("all_models_loaded"):
                return True
        except Exception:
            pass
        time.sleep(1)
    return False


def load(model_id):
    if EXTERNAL:
        return True, 0.0, None
    t0 = time.perf_counter()
    try:
        r = http("POST", "/load", {"model_name": model_id, "ctx_size": CTX_SIZE}, timeout=LOAD_TIMEOUT)
        ok = r.get("status") == "success"
        err = None if ok else json.dumps(r)[:500]
    except urllib.error.HTTPError as e:
        ok, err = False, f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}"
    except Exception as e:
        ok, err = False, repr(e)[:500]
    return ok, time.perf_counter() - t0, err


SAMPLING = "greedy"   # or "recommended" (per-family presets from sampling_presets.json)


def sampling_for(model_id):
    if SAMPLING != "recommended":
        return {"temperature": 0}
    presets = json.load(open(os.path.join(HERE, "sampling_presets.json"), encoding="utf-8"))["presets"]
    for p in presets:
        if re.search(p["match"], model_id):
            return {k: v for k, v in p.items() if k != "match"}
    return {"temperature": 0.6, "top_p": 0.95}


def chat(model_id, prompt, max_tokens=MAX_TOKENS, timeout=REQ_TIMEOUT):
    """Streamed chat. Returns dict with texts, client timings, server timings."""
    body = {"model": model_id, "messages": [{"role": "user", "content": prompt}],
            "stream": True, **sampling_for(model_id), "seed": SEED, "max_tokens": max_tokens,
            "cache_prompt": False, "stream_options": {"include_usage": True}}
    req = urllib.request.Request(BASE + "/chat/completions", data=json.dumps(body).encode(),
                                 method="POST", headers={"Content-Type": "application/json"})
    res = {"content": "", "reasoning": "", "finish_reason": None, "usage": None, "timings": None,
           "error": None, "t_first_token": None, "t_first_content": None, "t_total": None,
           "timed_out": False}
    content_marks = []  # (t, cumulative content length) to locate the post-</think> answer start
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            for raw in r:
                now = time.perf_counter() - t0
                if now > timeout:
                    res["timed_out"] = True
                    res["error"] = "request timeout"
                    break
                line = raw.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                payload = line[5:].strip()
                if payload == "[DONE]":
                    break
                try:
                    ev = json.loads(payload)
                except json.JSONDecodeError:
                    continue
                if ev.get("usage"):
                    res["usage"] = ev["usage"]
                if ev.get("timings"):
                    res["timings"] = ev["timings"]
                if "error" in ev:
                    res["error"] = json.dumps(ev["error"])[:500]
                for ch in ev.get("choices") or []:
                    d = ch.get("delta") or {}
                    rc = d.get("reasoning_content") or d.get("reasoning") or ""
                    c = d.get("content") or ""
                    if (rc or c) and res["t_first_token"] is None:
                        res["t_first_token"] = now
                    if rc:
                        res["reasoning"] += rc
                    if c:
                        res["content"] += c
                        content_marks.append((now, len(res["content"])))
                    if ch.get("finish_reason"):
                        res["finish_reason"] = ch["finish_reason"]
    except urllib.error.HTTPError as e:
        res["error"] = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}"
    except Exception as e:
        res["error"] = repr(e)[:500]
    res["t_total"] = time.perf_counter() - t0

    # Answer start: first non-whitespace content after </think> if present, else first content.
    content = res["content"]
    start = 0
    if "</think>" in content:
        start = content.rfind("</think>") + len("</think>")
        while start < len(content) and content[start].isspace():
            start += 1
    for t, n in content_marks:
        if n > start:
            res["t_first_content"] = t
            break
    return res


def split_answer(res):
    """Separate inline <think> reasoning from the final answer."""
    content = res["content"]
    reasoning = res["reasoning"]
    if "</think>" in content:
        i = content.rfind("</think>")
        reasoning = (reasoning + "\n" + content[:i].replace("<think>", "")).strip()
        content = content[i + len("</think>"):].strip()
    elif content.lstrip().startswith("<think>"):
        # never closed -> everything is reasoning (likely truncated)
        reasoning = (reasoning + "\n" + content.replace("<think>", "")).strip()
        content = ""
    return reasoning, content


def main():
    global RAW, PERF, LOG, QFILE, CTX_SIZE, REQ_TIMEOUT, SAMPLING, BASE, EXTERNAL
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=BASE, help="OpenAI-compatible base URL (default: Lemonade)")
    ap.add_argument("--external", help="model id for a model already served at --base by another engine")
    ap.add_argument("--size-gb", type=float, help="model size to record with --external")
    ap.add_argument("--include-npu", action="store_true", help="also list FastFlowLM (NPU) chat models")
    ap.add_argument("--models", help="comma-separated model ids (default: all chat models)")
    ap.add_argument("--questions", help="comma-separated question ids (default: all)")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--retry-failed", action="store_true", help="retry models whose load failed")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS)
    ap.add_argument("--tag", default="", help="question set tag, e.g. 'hard' -> questions_hard.json, raw_hard.jsonl")
    ap.add_argument("--ctx", type=int, default=CTX_SIZE)
    ap.add_argument("--timeout", type=int, default=REQ_TIMEOUT, help="seconds per question")
    ap.add_argument("--models-file", help="file with one model id per line")
    ap.add_argument("--pairs-file", help="JSON list of [model, qid] pairs to run (only those)")
    ap.add_argument("--sampling", choices=["greedy", "recommended"], default="greedy")
    ap.add_argument("--qtag", default="", help="question file tag if different from --tag (e.g. rerun uses hard questions)")
    args = ap.parse_args()
    CTX_SIZE, REQ_TIMEOUT, SAMPLING = args.ctx, args.timeout, args.sampling
    BASE, EXTERNAL = args.base.rstrip("/"), bool(args.external)
    if args.include_npu:
        EXCLUDE_RECIPES.discard("flm")
    if args.tag:
        RAW = os.path.join(RES, f"raw_{args.tag}.jsonl")
        PERF = os.path.join(RES, f"models_perf_{args.tag}.jsonl")
        LOG = os.path.join(RES, f"progress_{args.tag}.log")
        QFILE = os.path.join(HERE, f"questions_{args.tag}.json")
    if args.qtag:
        QFILE = os.path.join(HERE, f"questions_{args.qtag}.json")

    os.makedirs(RES, exist_ok=True)
    questions = json.load(open(QFILE, encoding="utf-8"))
    if args.questions:
        wanted = set(args.questions.split(","))
        questions = [q for q in questions if q["id"] in wanted]

    if EXTERNAL:
        models = [{"id": args.external, "size_gb": args.size_gb, "recipe": "external",
                   "labels": ["chat"], "checkpoint": None}]
    else:
        models = model_list()
    pairs = None
    if args.pairs_file:
        pairs = {tuple(x) for x in json.load(open(args.pairs_file, encoding="utf-8"))}
        args.models = ",".join(sorted({m for m, _ in pairs}))
    if args.models_file:
        args.models = ",".join(l.strip() for l in open(args.models_file, encoding="utf-8") if l.strip())
    if args.models:
        wanted = args.models.split(",")
        models = [m for m in models if m["id"] in wanted]
    if not args.tag and not EXTERNAL:
        with open(os.path.join(HERE, "models.txt"), "w", encoding="utf-8") as f:
            for m in model_list():
                f.write(f"{m['id']}\t{m['size_gb']}\n")
    if args.list:
        for m in models:
            print(f"{m['size_gb']:>6}  {m['id']}")
        print(len(models), "models")
        return

    done = {(r["model"], r["qid"]) for r in read_jsonl(RAW) if not r.get("error") or r.get("timed_out")}
    failed_loads = {p["model"] for p in read_jsonl(PERF) if not p.get("load_ok")}
    loaded_ok = {p["model"] for p in read_jsonl(PERF) if p.get("load_ok")}
    total = len(models) * len(questions)
    log(f"START {len(models)} models x {len(questions)} questions; already done {len(done)}")

    for mi, m in enumerate(models, 1):
        mid = m["id"]
        todo = [q for q in questions if (mid, q["id"]) not in done and (pairs is None or (mid, q["id"]) in pairs)]
        if not todo:
            continue
        if mid in failed_loads and not args.retry_failed:
            log(f"skip {mid} (previous load failure)")
            continue

        log(f"[{mi}/{len(models)}] {mid} ({m['size_gb']} GB) - {len(todo)} questions to run")
        unload_all()
        ok, load_s, err = load(mid)
        warm = None
        if ok:
            w = chat(mid, "Reply with the single word: ready", max_tokens=64, timeout=600)
            warm = {"t_total": w["t_total"], "t_first_token": w["t_first_token"], "error": w["error"]}
            if w["error"]:
                ok, err = False, "warm-up failed: " + w["error"]
        # Record load perf only for the first successful load (subsequent resumes are warm-cache)
        if not ok or mid not in loaded_ok:
            append(PERF, {"model": mid, "size_gb": m["size_gb"], "recipe": m["recipe"],
                          "labels": m["labels"], "load_ok": ok, "load_time_s": round(load_s, 3),
                          "load_error": err, "warmup": warm, "ctx_size": CTX_SIZE,
                          "resumed_load": mid in loaded_ok, "ts": datetime.now().isoformat()})
            loaded_ok.add(mid) if ok else None
        if not ok:
            log(f"   LOAD FAILED in {load_s:.1f}s: {err}")
            unload_all()
            continue
        log(f"   loaded in {load_s:.1f}s")

        consecutive_err = 0
        for q in todo:
            res = chat(mid, q["prompt"], max_tokens=args.max_tokens, timeout=REQ_TIMEOUT)
            try:
                stats = None if EXTERNAL else http("GET", "/stats")
            except Exception:
                stats = None
            reasoning, answer = split_answer(res)
            t = res["timings"] or {}
            u = res["usage"] or {}
            rec = {"model": mid, "qid": q["id"], "area": q["area"],
                   "answer": answer, "reasoning": reasoning,
                   "finish_reason": res["finish_reason"], "error": res["error"],
                   "timed_out": res["timed_out"],
                   "client_ttft_s": res["t_first_token"], "client_ttfa_s": res["t_first_content"],
                   "total_s": res["t_total"],
                   "prompt_tokens": u.get("prompt_tokens"), "completion_tokens": u.get("completion_tokens"),
                   "server_prompt_ms": t.get("prompt_ms"), "server_cache_n": t.get("cache_n"),
                   "server_decode_tps": t.get("predicted_per_second"),
                   "server_prefill_tps": t.get("prompt_per_second"),
                   # engine-independent decode rate (Strata may not send llama.cpp timings)
                   "client_decode_tps": (u.get("completion_tokens") / (res["t_total"] - res["t_first_token"])
                                         if u.get("completion_tokens") and res["t_first_token"]
                                         and res["t_total"] > res["t_first_token"] else None),
                   "engine": "external" if EXTERNAL else "lemonade",
                   "stats": stats, "sampling": sampling_for(mid), "ts": datetime.now().isoformat()}
            append(RAW, rec)
            done.add((mid, q["id"]))
            tps = rec["server_decode_tps"]
            log(f"   {q['id']} {rec['finish_reason'] or 'ERR'} {rec['completion_tokens']} tok "
                f"{res['t_total']:.1f}s tps={tps and round(tps, 1)} ttft={rec['client_ttft_s'] and round(rec['client_ttft_s'], 2)}"
                + (f" ERROR {res['error']}" if res["error"] else ""))
            consecutive_err = consecutive_err + 1 if res["error"] and not res["timed_out"] else 0
            if consecutive_err >= 3:
                log(f"   aborting {mid}: 3 consecutive errors")
                break
        unload_all()
        n_done = sum(1 for k in done if k[1] in {q['id'] for q in questions})
        log(f"   finished {mid}; overall progress {n_done}/{total}")
    log("ALL DONE")


if __name__ == "__main__":
    main()
