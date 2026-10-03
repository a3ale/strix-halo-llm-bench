"""Execute model-written code for hard-set coding questions and report pass/fail.

  python codetest.py HCD04 [MODEL_PREFIX]

For each answer: extracts the python code block defining the target (function/class),
runs it in a subprocess together with a test driver (20 s timeout) and prints a summary.
Results are hints for grading — the grade is still assigned by reading the answer.
"""
import json, os, re, subprocess, sys, tempfile, textwrap

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "results", f"raw_{os.environ.get('BENCH_TAG', 'hard')}.jsonl")

TESTS = {
    # target regex that must appear in the chosen block, driver code
    "HCD04": (r"def\s+evaluate\s*\(", textwrap.dedent("""
        cases = [("2+3*4",14),("(2+3)*4",20),("8/4/2",1),("-3+5",2),("2*(3+(4-1))",12),("2*-3",-6),("1.5*2",3),(" 7 - 2 - 1 ",4)]
        ok = 0
        for e, want in cases:
            try:
                got = evaluate(e); good = abs(float(got) - want) < 1e-9
            except Exception as ex:
                got, good = repr(ex)[:40], False
            ok += good
            if not good: print("  FAIL", repr(e), "->", got, "want", want)
        for bad, exc in [("2+", ValueError), ("(1+2", ValueError), ("1/0", ZeroDivisionError), ("2 3", ValueError)]:
            try:
                evaluate(bad); print("  FAIL", repr(bad), "no exception")
            except exc:
                ok += 1
            except Exception as ex:
                print("  FAIL", repr(bad), "raised", type(ex).__name__)
        print(f"RESULT {ok}/12")
    """)),
    "HCD07": (r"def\s+\w*(dijkstra|shortest)\w*\s*\(", textwrap.dedent("""
        import inspect
        fn = [v for k, v in list(globals().items()) if callable(v) and re.search(r"dijkstra|shortest", k, re.I) and inspect.isfunction(v)][0]
        g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 5)], "C": [("D", 1)], "D": [], "E": [("A", 1)]}
        ok = 0
        def call(s, t):
            try: return fn(g, s, t)
            except TypeError: return fn(graph=g, start=s, end=t)
        try:
            r = call("A", "D"); d, p = (r[0], r[1]) if isinstance(r, tuple) else (None, None)
            if d == 4 and list(p) == ["A", "B", "C", "D"]: ok += 1
            else: print("  FAIL A->D", r)
        except Exception as ex: print("  FAIL A->D", repr(ex)[:80])
        try:
            r = call("A", "E"); d, p = r[0], r[1]
            if d == float("inf") and not p: ok += 1
            else: print("  FAIL unreachable", r)
        except Exception as ex: print("  FAIL unreachable", repr(ex)[:80])
        try:
            r = call("A", "A")
            if r[0] == 0: ok += 1
            else: print("  FAIL A->A", r)
        except Exception as ex: print("  FAIL A->A", repr(ex)[:80])
        print(f"RESULT {ok}/3")
    """)),
    "HCD03": (r"class\s+\w+", textwrap.dedent("""
        import threading, time, inspect
        cls = [v for k, v in list(globals().items()) if inspect.isclass(v) and hasattr(v, "put") and hasattr(v, "get") and v.__module__ == "__main__"][0]
        ok = 0
        q = cls(3)
        # 1) timeout on empty get
        t0 = time.time()
        try:
            q.get(timeout=0.2); print("  FAIL empty get returned")
        except TimeoutError:
            ok += 1 if time.time() - t0 < 1.5 else 0
        except Exception as ex: print("  FAIL empty get raised", type(ex).__name__)
        # 2) timeout on full put
        for i in range(3): q.put(i)
        try:
            q.put(99, timeout=0.2); print("  FAIL full put returned")
        except TimeoutError: ok += 1
        except Exception as ex: print("  FAIL full put raised", type(ex).__name__)
        for i in range(3): q.get()
        # 3) 4 producers x 4 consumers stress
        N = 2000; got = []; lock = threading.Lock()
        def prod(k):
            for i in range(N): q.put((k, i))
        def cons():
            for _ in range(N):
                x = q.get()
                with lock: got.append(x)
        ts = [threading.Thread(target=prod, args=(k,)) for k in range(4)] + [threading.Thread(target=cons) for _ in range(4)]
        for t in ts: t.daemon = True; t.start()
        for t in ts: t.join(15)
        if len(got) == 4 * N and len(set(got)) == 4 * N: ok += 1
        else: print("  FAIL stress: got", len(got), "unique", len(set(got)))
        print(f"RESULT {ok}/3")
    """)),
}


def blocks(ans):
    return re.findall(r"```(?:python|py)?\s*\n(.*?)```", ans, re.S)


def main():
    qid = sys.argv[1]
    mp = sys.argv[2] if len(sys.argv) > 2 else ""
    target, driver = TESTS[qid]
    for l in open(RAW, encoding="utf-8"):
        r = json.loads(l)
        if r["qid"] != qid or not r["model"].startswith(mp):
            continue
        bs = blocks(r.get("answer") or "")
        cand = [b for b in bs if re.search(target, b)]
        if not cand:
            print(f"{r['model'][:34]:34} NO CODE BLOCK with target"); continue
        code = max(cand, key=len)
        imports = "\n".join(sorted({ln for b in bs for ln in b.splitlines() if re.match(r"\s*(import|from)\s+\w+", ln) and not ln.startswith(" ")}))
        # strip demo sections that would block (input(), infinite loops) — drop `if __name__` blocks
        code = re.split(r"\nif __name__\s*==", code)[0]
        # keep only imports, function/class definitions and simple constant assignments (drop demo calls)
        import ast
        try:
            tree = ast.parse(code)
            keep = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef,
                    ast.AsyncFunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign))]
            defined = {n.name for n in keep if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
            def calls_user(n):
                return any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id in defined for c in ast.walk(n))
            dropped, kept2 = set(), []
            for n in keep:
                if isinstance(n, (ast.Assign, ast.AnnAssign)):
                    names = {x.id for x in ast.walk(n.value) if isinstance(x, ast.Name)} if n.value is not None else set()
                    if calls_user(n) or names & dropped:
                        tg = n.targets if isinstance(n, ast.Assign) else [n.target]
                        dropped |= {x.id for t in tg for x in ast.walk(t) if isinstance(x, ast.Name)}
                        continue
                kept2.append(n)
            keep = kept2
            code = "\n\n".join(ast.get_source_segment(code, n) for n in keep)
        except SyntaxError as ex:
            print(f"{r['model'][:34]:34} SYNTAX ERROR in code: {ex}"); continue
        prog = "import re\n" + imports + "\n" + code + "\n\n" + driver
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
            f.write(prog); path = f.name
        runs = 3 if qid == "HCD03" else 1
        summary = []
        for _ in range(runs):
            try:
                p = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=25)
                out = p.stdout.strip().splitlines()
                res = [x for x in out if x.startswith("RESULT")]
                summary.append(res[-1][7:] if res else ("ERR " + (p.stderr.strip().splitlines() or ['?'])[-1][:70]))
            except subprocess.TimeoutExpired:
                summary.append("HANG")
        if runs > 1:
            print(f"{r['model'][:34]:34} runs: {' | '.join(summary)}"); os.unlink(path); continue
        try:
            p = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=25)
            out = (p.stdout.strip().splitlines() or [""])
            res = [x for x in out if x.startswith("RESULT")]
            print(f"{r['model'][:34]:34} {res[-1] if res else 'NO RESULT'}  {('ERR: ' + p.stderr.strip().splitlines()[-1][:90]) if p.returncode and p.stderr.strip() else ''}")
            for x in out:
                if "FAIL" in x: print("     " + x.strip()[:140])
        except subprocess.TimeoutExpired:
            print(f"{r['model'][:34]:34} TIMEOUT (deadlock or hang)")
        finally:
            os.unlink(path)


if __name__ == "__main__":
    main()
