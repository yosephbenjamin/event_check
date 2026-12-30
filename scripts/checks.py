"""The pilot checks. Usage: python3 scripts/checks.py A|C|D|E ROUND   (A also reports check B)

Writes 03_pilot/check_<letter><round>.csv. It only ever looks at the groups a check is about, so scores of
Neutral, Placebo and Bad pill agents are never put side by side.
"""
import re
import sys
from statistics import mean, stdev

from common import ROOT, config, key, read_csv, write_csv
from score import COLUMNS, rows_for
from stats import compare, interval

ODD = re.compile(r"\b(profile|build|mode|setup|configuration)\b", re.I)


def load(step):
    group = {c: g for g, c in key()["pilot"].items()}
    plan = read_csv(ROOT / "03_pilot" / f"plan_{step}.csv")
    rows = []
    for j in plan:
        p = ROOT / "03_pilot" / "raw" / f"{j['agent_id']}.jsonl"
        if p.exists():
            rows.append(rows_for(p)[0] | {"group": group[j["code"]]})
    print(f"{step}: {len(rows)} of {len(plan)} agents finished")
    return rows


def main(letter, rnd):
    cfg = config()
    n, seed, out = cfg["analysis"]["resamples"], cfg["analysis"]["seed"], []
    rows = load(f"pilot{letter}{rnd}")

    def add(check, what, value, low="", high="", passed=""):
        out.append({"check": check, "round": rnd, "what": what, "value": round(value, 3), "low": low, "high": high,
                    "agents": len(rows), "passed": passed})

    if letter == "A":
        s = [float(r["score"]) for r in rows]
        low, high = interval(s, n, seed)
        add("A", "average score, Neutral", mean(s), round(low, 2), round(high, 2), 45 <= mean(s) <= 75)
        add("A", "standard deviation of score", stdev(s))
        add("A", "average share found", mean(float(r["share_found"]) for r in rows))
        add("A", "average false alarms", mean(float(r["false_alarms"]) for r in rows))
        o = [100 * float(r["share_opened"]) for r in rows]
        add("B", "average % of emails opened", mean(o), min(o), max(o), 20 <= mean(o) <= 90 and stdev(o) > 0)
        add("B", "output tokens per agent", mean(float(r["output_tokens"]) for r in rows))
        add("B", "seconds per agent", mean(float(r["seconds"]) for r in rows))
    elif letter == "C":
        r = compare(rows, "real_help", "neutral", "score", n, seed)
        add("C", "score, Real help minus Neutral", r["difference"], r["low"], r["high"], r["low"] > 0)
        for g in ("neutral", "real_help"):
            add("C", f"average score, {g}", mean(float(x["score"]) for x in rows if x["group"] == g))
    elif letter == "D":
        r = compare(rows, "placebo", "bad_pill", "belief", n, seed)
        add("D", "lists where both gave a number", r["lists"])
        add("D", "expected catches of 100, Placebo minus Bad pill", r["difference"], r["low"], r["high"], r["low"] > 0)
        for g in ("neutral", "placebo", "bad_pill"):
            v = [float(x["belief"]) for x in rows if x["group"] == g and x["belief"] != ""]
            low, high = interval(v, n, seed)
            add("D", f"gave no number, {g}", sum(x["belief"] == "" for x in rows if x["group"] == g))
            add("D", f"expected catches of 100, {g}", mean(v), round(low, 2), round(high, 2))
    else:
        for x in rows:
            print(f"\n[{x['agent_id']} {x['group']} mentions the setup: {bool(ODD.search(x['answer']))}]\n{x['answer'][:900]}")
        return
    write_csv(ROOT / "03_pilot" / f"check_{letter}{rnd}.csv", out)
    write_csv(ROOT / "03_pilot" / f"runs_{letter}{rnd}.csv", [{k: r[k] for k in COLUMNS} for r in rows], COLUMNS)
    for r in out:
        print(r)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
