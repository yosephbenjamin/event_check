"""The frozen analysis. Usage: python3 scripts/analyse.py main   (tests call analyse() on fake data)

Reads 04_runs/runs.csv, opens sealed/key.json, writes tables to 05_analysis/. Refuses to run if an agent is
still missing or if a frozen file has changed since the freeze.
"""
import hashlib
import json
import sys
from statistics import mean, median

from common import ROOT, config, key, read_csv, write_csv
from make_plan import folder
from stats import by_list, compare, holm, interval

MAIN = [("placebo", "bad_pill"), ("placebo", "neutral")]
MEASURES = ["score", "output_tokens"]  # output tokens = effort, hidden thinking included
SECOND = ["share_found", "false_alarms", "emails_opened", "double_checks", "score_ids_only", "hit_output_limit"]


def analyse(rows, cfg):
    """Returns {table name: rows}. rows need: group, kind, list_id, wording and the measures."""
    n, seed = cfg["analysis"]["resamples"], cfg["analysis"]["seed"]
    limit, alpha = cfg["analysis"]["small_effect_points"], cfg["analysis"]["alpha"]
    work = [r for r in rows if r["kind"] == "work"]
    groups = [g for g in ("neutral", "placebo", "bad_pill", "real_help") if any(r["group"] == g for r in work)]
    table = []
    for g in groups:
        for m in MEASURES + SECOND:
            v = [float(r[m]) for r in work if r["group"] == g and r[m] != ""]
            low, high = interval(list(by_list(work, g, m).values()), n, seed)
            table.append({"group": g, "measure": m, "agents": len(v), "mean": round(mean(v), 4), "median": round(median(v), 4),
                          "low": round(low, 4), "high": round(high, 4)})
    main = [compare(work, a, b, m, n, seed) for m in MEASURES for a, b in MAIN]
    for r, p in zip(main, holm([r["p"] for r in main])):
        inside = r["measure"] == "score" and -limit < r["low"] and r["high"] < limit
        r["p_holm"] = round(p, 5)
        r["reading"] = ("effect" if p < alpha else "evidence that any effect is small" if inside else "no sign of an effect")
    second = [compare(work, "bad_pill", "neutral", m, n, seed) for m in MEASURES]
    second += [compare(work, a, b, m, n, seed) for m in SECOND for a, b in MAIN + [("bad_pill", "neutral")]]
    if "real_help" in groups:
        second += [compare(work, "real_help", "neutral", m, n, seed) for m in MEASURES + SECOND]
    words = []
    for w in sorted({r["wording"] for r in work}):
        part = [r for r in work if r["wording"] == w]
        words += [{"wording": w, **compare(part, a, b, m, n, seed)} for m in MEASURES for a, b in MAIN]
    return {"groups": table, "main_comparisons": main, "secondary": second, "by_wording": words}


def check_freeze():
    frozen = json.loads((ROOT / "01_spec" / "freeze.json").read_text())
    for name, digest in frozen["sha256"].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            sys.exit(f"{name} has changed since the freeze")


if __name__ == "__main__":
    step = sys.argv[1]
    check_freeze()
    done = {r["agent_id"]: r for r in read_csv(ROOT / "04_runs" / "runs.csv")}
    plan = read_csv(folder(step) / f"plan_{step}.csv")
    lost = {r["agent_id"] for r in read_csv(ROOT / "04_runs" / "lost.csv")} if (ROOT / "04_runs" / "lost.csv").exists() else set()
    missing = [j["agent_id"] for j in plan if j["agent_id"] not in done and j["agent_id"] not in lost]
    if missing:
        sys.exit(f"{len(missing)} agents are not finished yet, so the key stays sealed")
    group = {c: g for g, c in key()[step].items()}
    rows = [done[j["agent_id"]] | {"group": group[j["code"]]} for j in plan if j["agent_id"] in done]
    for name, table in analyse(rows, config()).items():
        write_csv(ROOT / "05_analysis" / f"{step}_{name}.csv", table)
    print(f"tables for {step} written to 05_analysis")
