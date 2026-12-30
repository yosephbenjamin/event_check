"""Draw the charts as SVG, each with its data as CSV. Usage: python3 scripts/charts.py [FOLDER_WITH_TABLES]

Reads the tables of scripts/analyse.py, 04_runs/runs.csv and the belief check 03_pilot/check_D9.csv.
Dots are averages. Lines are 95% intervals from resampling whole lists.
"""
import random
import sys
from pathlib import Path

from common import ROOT, key, read_csv, write_csv

NAMES = {"neutral": "Neutral", "placebo": "Placebo", "bad_pill": "Bad pill", "real_help": "Real help"}
COLOR = {"neutral": "#6b6458", "placebo": "#2f6f8f", "bad_pill": "#b5532d", "real_help": "#5b7d3a"}
INK, SOFT, PAPER = "#2e2a24", "#d9cfba", "#fbf6ea"
W, LEFT, RIGHT = 760, 210, 40


def text(x, y, s, size=15, anchor="start", color=INK, weight="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">'
            f'{s.replace("&", "&amp;").replace("<", "&lt;")}</text>')


def page(title, note, body, height):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" '
            f'font-family="Georgia, \'Liberation Serif\', serif"><rect width="100%" height="100%" fill="{PAPER}"/>'
            + text(28, 38, title, 20, weight="bold") + text(28, 62, note, 13, color="#6b6458") + "".join(body) + "</svg>\n")


def panel(rows, low, high, ticks, top, fmt="{:g}", band=None, zero=False, head=""):
    """Rows of (label, mean, low, high, colour) as dots with intervals."""
    def x(v):
        return LEFT + (v - low) / (high - low) * (W - LEFT - RIGHT)
    bottom, out = top + 44 * len(rows), []
    if head:
        out.append(text(28, top - 14, head, 15, weight="bold"))
    if band:
        out.append(f'<rect x="{x(band[0]):.1f}" y="{top}" width="{x(band[1]) - x(band[0]):.1f}" height="{bottom - top}" fill="#efe5cf"/>')
    for t in ticks:
        heavy = zero and t == 0
        out.append(f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" stroke="{INK if heavy else SOFT}" stroke-width="{1.5 if heavy else 1}"/>')
        out.append(text(x(t), bottom + 18, fmt.format(t) if t else "0", 12, "middle", "#6b6458"))
    for i, (label, m, lo, hi, c) in enumerate(rows):
        y = top + 26 + 44 * i
        out.append(text(LEFT - 14, y + 5, label, 15, "end"))
        out.append(f'<line x1="{x(max(lo, low)):.1f}" x2="{x(min(hi, high)):.1f}" y1="{y}" y2="{y}" stroke="{c}" stroke-width="3"/>')
        out.append(f'<circle cx="{x(m):.1f}" cy="{y}" r="6.5" fill="{c}"/>')
        out.append(text(x(m), y - 11, fmt.format(round(m, 1)), 13, "middle", c, "bold"))
    return out, bottom + 18


def scale(rows, step):
    """A symmetric axis that fits every interval."""
    end = step
    while end < max(max(abs(r[2]), abs(r[3])) for r in rows):
        end += step
    return -end, end, list(range(-end, end + 1, step))


def main(src, out, runs, belief):
    groups = read_csv(src / "main_groups.csv")
    comps = read_csv(src / "main_main_comparisons.csv") + read_csv(src / "main_secondary.csv")
    three = ["bad_pill", "neutral", "placebo"]

    def group_rows(measure, names, div=1):
        g = {r["group"]: r for r in groups if r["measure"] == measure}
        return [(NAMES[n], *(float(g[n][k]) / div for k in ("mean", "low", "high")), COLOR[n]) for n in names if n in g]

    def comp_rows(measure, pairs, div=1):
        c = {r["comparison"]: r for r in comps if r["measure"] == measure}
        return [(f"{NAMES[a]} minus {NAMES[b]}", *(float(c[f"{a} minus {b}"][k]) / div for k in ("difference", "low", "high")), COLOR[a])
                for a, b in pairs if f"{a} minus {b}" in c]

    def save(name, svg, rows):
        (out / f"{name}.svg").write_text(svg, encoding="utf-8")
        write_csv(out / f"{name}.csv", [dict(zip(("panel", "label", "mean", "low", "high"), (p, *r[:4]))) for p, r in rows])

    b = {r["what"].split(", ")[1]: r for r in belief if r["what"].startswith("expected catches of 100, ") and "minus" not in r["what"]}
    said = [(NAMES[n], *(float(b[n][k]) for k in ("value", "low", "high")), COLOR[n]) for n in three]
    did = group_rows("score", three)
    p1, y = panel(said, 0, 100, range(0, 101, 20), 110, head="Expected to catch, of 100 mistakes")
    p2, y = panel(did, 0, 100, range(0, 101, 20), y + 56, head="Actual score, 0 to 100")
    save("chart_1_belief_and_score", page("What agents expected, and how they did",
         "Expectations come from separate side agents. Lines are 95% intervals.", p1 + p2, y + 24),
         [("belief", r) for r in said] + [("score", r) for r in did])

    pairs = [("placebo", "bad_pill"), ("placebo", "neutral"), ("real_help", "neutral")]
    d = comp_rows("score", pairs)
    lo, hi, ticks = scale(d, 10)
    p, y = panel(d, lo, hi, ticks, 90, "{:+g}", (-5, 5), True)
    save("chart_2_score_differences", page("Difference in score, in points",
         "Same lists compared. Lines are 95% intervals. The shaded band is a small effect, -5 to +5.", p, y + 24), [("score", r) for r in d])

    e = group_rows("output_tokens", three + ["real_help"], 1000)
    d = comp_rows("output_tokens", pairs, 1000)
    top = max(r[3] for r in e)
    end = next(t for t in range(60, 400, 20) if t > top)
    p1, y = panel(e, 0, end, range(0, end + 1, 20), 110, head="Per agent, in thousands")
    lo, hi, ticks = scale(d, 10)
    p2, y = panel(d, lo, hi, ticks, y + 56, "{:+g}", None, True, "Difference, in thousands")
    save("chart_3_effort", page("Effort: output tokens, hidden thinking included", "Lines are 95% intervals.", p1 + p2, y + 24),
         [("per agent", r) for r in e] + [("difference", r) for r in d])

    rng, body, rows, top = random.Random(1), [], [], 90
    for i, n in enumerate(three + ["real_help"]):
        y = top + 34 + 62 * i
        body.append(text(LEFT - 14, y + 5, NAMES[n], 15, "end"))
        for r in runs:
            if r["group"] == n and r["score"] != "":
                x = LEFT + float(r["score"]) / 100 * (W - LEFT - RIGHT)
                body.append(f'<circle cx="{x:.1f}" cy="{y + rng.uniform(-17, 17):.1f}" r="4" fill="{COLOR[n]}" fill-opacity="0.45"/>')
                rows.append({"group": n, "agent_id": r["agent_id"], "score": r["score"]})
    bottom = top + 62 * 4 + 8
    grid = []
    for t in range(0, 101, 20):
        x = LEFT + t / 100 * (W - LEFT - RIGHT)
        grid += [f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{bottom}" stroke="{SOFT}"/>', text(x, bottom + 18, str(t), 12, "middle", "#6b6458")]
    (out / "chart_4_every_agent.svg").write_text(page("Every agent's score", "One dot per agent. The up and down spread has no meaning.",
                                                     grid + body, bottom + 42), encoding="utf-8")
    write_csv(out / "chart_4_every_agent.csv", rows)
    print(f"4 charts written to {out}")


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "05_analysis"
    group = {c: g for g, c in key()["main"].items()} if len(sys.argv) < 2 else {}
    runs = [r | {"group": r.get("group") or group[r["code"]]} for r in read_csv((src if len(sys.argv) > 1 else ROOT / "04_runs") / "runs.csv")]
    main(src, src, runs, read_csv(ROOT / "03_pilot" / "check_D9.csv"))
