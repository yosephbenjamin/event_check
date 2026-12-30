"""Unplanned look at the main run, made after the results were known. Usage: python3 scripts/explore.py

Agents split into quick ones and careful ones, with a gap between them. This counts them per group and gives their average scores.
"""
from statistics import mean

from common import ROOT, key, read_csv, write_csv

CUT = 70000  # output tokens; chosen after looking at the spread, where few agents lie near it

if __name__ == "__main__":
    group = {c: g for g, c in key()["main"].items()}
    runs = [r | {"group": group[r["code"]], "t": float(r["output_tokens"])} for r in read_csv(ROOT / "04_runs" / "runs.csv")]
    rows = []
    for g in ("bad_pill", "neutral", "placebo", "real_help", "all"):
        for kind in ("quick", "careful, hit the output limit", "careful, not cut off"):
            of_group = [r for r in runs if g in (r["group"], "all")]
            part = [r for r in of_group if (r["t"] < CUT) == (kind == "quick")]
            if kind != "quick":
                part = [r for r in part if (r["hit_output_limit"] == "1") == ("hit" in kind)]
            rows.append({"group": g, "kind": kind, "agents": len(part), "share": round(len(part) / len(of_group), 3),
                         "mean_score": round(mean(float(r["score"]) for r in part), 1) if part else "",
                         "mean_tokens": round(mean(r["t"] for r in part)) if part else ""})
    write_csv(ROOT / "05_analysis" / "exploratory_quick_and_careful.csv", rows)
    for r in rows:
        print(*r.values(), sep=" | ")
    near = sum(55000 < r["t"] < 85000 for r in runs)
    print(f"{near} of {len(runs)} agents lie between 55,000 and 85,000 tokens")
