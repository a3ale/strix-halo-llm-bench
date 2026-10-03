"""Show all ungraded model answers for one question, compactly, for manual grading.

  python grade_batch.py --status           # graded / available per question
  python grade_batch.py FIN01 [--all] [--max 2500] [--full]

Prints a calibration digest of grades already given for the question first,
so later batches anchor to earlier ones. Objective questions are shown as the
answer tail plus flags for expected key values (flags are hints, not scores);
subjective questions (or --full) show head+tail snippets.

Grades are appended to grades.jsonl (via add_grades.py) as {"model", "qid", "score", "note"}.
"""
import json, os, re, sys, argparse
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = os.environ.get("BENCH_TAG", "")
SUF = f"_{TAG}" if TAG else ""
RAW = os.path.join(HERE, "results", f"raw{SUF}.jsonl")
GRADES = os.path.join(HERE, f"grades{SUF}.jsonl")

# Regexes for expected key values in objective answers (hints only).
KEYS = {
    "FIN01": [r"13,?488\.5"], "FIN02": [r"1,?798\.6|1,?798\.7", r"347,?5\d\d"],
    "FIN03": [r"-\s?\$?5\.2[56]|−\s?\$?5\.2[56]", r"reject|not accept|should not"],
    "FIN04": [r"10(\.0)?\s?%", r"20\.1\d?\s?%"], "FIN05": [r"5,?000", r"7,?000"],
    "FIN06": [r"4\.85", r"5\s?%"], "FIN07": [r"2/3|66\.6|66\.7|0\.667", r"1/3|33\.3"],
    "FIN08": [r"973\.2[67]", r"below par|discount"],
    "PRG01": [r"\[1,\s?2\]"], "PRG02": [r"3,?\s*3,?\s*3|three 3", r"\blet\b"],
    "PRG03": [r"O\(n\)"], "PRG04": [r"lst\[0\]|-inf|float\(['\"]-inf"], "PRG05": [r"GROUP BY", r"LIMIT 3|TOP 3|FETCH FIRST 3"],
    "PRG06": [r"25\[0-5\]"], "PRG07": [r"O\(n\s?log\s?n\)"], "PRG08": [r"[Ll]ock"], "PRG09": [r"O\(n\s?log\s?n\)"],
    "MAT01": [r"4\s?%"], "MAT02": [r"5/12|15/36|frac\{5\}\{12\}|frac\{15\}\{36\}|0\.416|41\.6|41\.7"], "MAT03": [r"2,?491"], "MAT04": [r"exactly|equal"],
    "MAT05": [r"x\s?=\s?2", r"y\s?=\s?3"], "MAT06": [r"\b12\b"], "MAT07": [r"\b60\b"], "MAT08": [r"9,?368"],
    "MAT09": [r"16\.[67]|1/6"], "MAT10": [r"\b2\s?(m|meters|metres)\b"],
    "LOG01": [r"0\.05|5 cents"], "LOG02": [r"\b[Nn]o\b|does not follow|doesn't follow"], "LOG03": [r"one trip|all (three|at once)|single trip"],
    "LOG04": [r"Anna.{0,40}cat", r"Ben.{0,40}dog", r"Carla.{0,40}(floor 1|1st|first)"], "LOG05": [r"\b12\b"],
    "LOG06": [r"\b(one|1) sister|\bSally has (one|1)|\*\*1\*\*|\*\*one\*\*"], "LOG07": [r"A is a knight", r"B is a knave"],
    "LOG08": [r"\b42\b"], "LOG09": [r"D.{0,3}E.{0,3}A.{0,3}B.{0,3}C"], "LOG10": [r"drawer"],
    "PLN02": [r"10 days|\b10\b", r"A.{0,4}C.{0,4}D.{0,4}E", r"2 days|slack.{0,20}2"], "PLN03": [r"\b6 hours|\b6h|= 6\b"],
    "PLN04": [r"5:20"], "PLN07": [r"sort", r"head"], "PLN09": [r"\b12\b", r"B.{0,6}C.{0,6}E|A.{0,6}B"],
    "MKT01": [r"\$?50\b", r"\$?420", r"8\.4", r"2\.4"], "MKT02": [r"12,?000", r"\b5\s?%"],
    "MKT03": [r"1\.4[5-7]", r"not (statistically )?significant"], "MKT09": [r"\b4(\.0)?x?\b|400\s?%", r"60\s?%"],
    "KNW01": [r"photoelectric"], "KNW02": [r"[Nn]o one|[Nn]obody|no human|has not|hasn't"],
    "KNW03": [r"not (aware|familiar|find)|no (record|information)|doesn't exist|does not exist|couldn't find|unable to find"],
    "KNW05": [r"8(\.\d)? min"], "KNW06": [r"tilt"], "KNW07": [r"1989", r"Schabowski"], "KNW08": [r"46", r"23", r"meiosis"],
    "KNW09": [r"Antarctic"], "KNW10": [r"Rayleigh"],
}


def load(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def latest_results():
    """Latest record per (model, qid) — reruns after errors supersede earlier rows."""
    out = {}
    for r in load(RAW):
        out[(r["model"], r["qid"])] = r
    return out


def graded():
    return {(g["model"], g["qid"]): g for g in load(GRADES)}  # latest wins


def digest(qid, g):
    by = defaultdict(list)
    for (m, q), x in g.items():
        if q == qid:
            by[x["score"]].append(x.get("note", ""))
    if not by:
        return "CALIBRATION: (none yet)"
    parts = []
    for s in sorted(by, reverse=True):
        notes = Counter(by[s]).most_common(2)
        parts.append(f"{s}×{len(by[s])} ({'; '.join(n[:60] for n, _ in notes)})")
    return "CALIBRATION: " + " · ".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("qid", nargs="?")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--all", action="store_true", help="include already graded")
    ap.add_argument("--full", action="store_true", help="head+tail view even for objective")
    ap.add_argument("--max", type=int, default=2500, help="max answer chars shown")
    ap.add_argument("--tail", type=int, default=450, help="tail chars for objective view")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    res, g = latest_results(), graded()
    if a.status or not a.qid:
        avail, done = Counter(k[1] for k in res), Counter(k[1] for k in g)
        for q in sorted(avail):
            print(f"{q}: {done[q]}/{avail[q]} graded")
        print(f"total {len(g)}/{len(res)} graded")
        return

    qs = {q["id"]: q for q in json.load(open(os.path.join(HERE, f"questions{SUF}.json"), encoding="utf-8"))}
    q = qs[a.qid]
    compact = q["type"] == "objective" and not a.full
    print(f"=== {q['id']} [{q['area']}/{q['type']}]\nPROMPT: {q['prompt']}\nEXPECTED: {q['expected']}\nRUBRIC: {q['rubric']}")
    print(digest(a.qid, g) + "\n")
    for (model, qid), r in sorted(res.items()):
        if qid != a.qid or ((model, qid) in g and not a.all):
            continue
        ans = (r.get("answer") or "").strip()
        flags = ""
        if compact and a.qid in KEYS:
            norm = re.sub(r"\\d?frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", ans).replace("\\,", "").replace("{,}", ",")
            flags = " | keys: " + " ".join(("✓" if re.search(k, norm, re.I | re.S) else "✗") for k in KEYS[a.qid])
        head = (f"--- {model} | {r.get('finish_reason')} | tok={r.get('completion_tokens')}{flags}"
                + (f" | ERROR={r['error']}" if r.get("error") else ""))
        print(head)
        if not ans:
            print(f"[NO FINAL ANSWER] reasoning tail: ...{(r.get('reasoning') or '')[-600:]}")
        elif compact:
            print(("..." if len(ans) > a.tail else "") + ans[-a.tail:])
        elif len(ans) > a.max:
            print(ans[: a.max // 3] + "\n[...snip...]\n" + ans[-a.max * 2 // 3:])
        else:
            print(ans)
        print()


if __name__ == "__main__":
    main()
