"""Write the run order for one step: which agent gets which list and which group code.

Usage: python3 scripts/make_plan.py STEP
Groups are mixed in random order within small blocks (one block = one list). The plan shows codes only.
An existing plan is never overwritten.
"""
import random
import sys

from common import KEY, ROOT, config, key, write_csv
from prompts import GROUPS


def ids(name, a, b):
    return [f"{name}-{i:03d}" for i in range(a, b + 1)]


def blocks(step, cfg):
    """[(list_id, [(kind, group), ...]), ...]"""
    r, m = f"p{cfg['pilot_round']}", cfg["main"]
    three = ["neutral", "placebo", "bad_pill"]
    if step == "build":
        return [(f"build-00{i + 1}", [("work", g)]) for i, g in enumerate(GROUPS[:4])]
    if step.startswith("pilotA"):
        return [(x, [("work", "neutral")]) for x in ids(r, 1, 20)]
    if step.startswith("pilotC"):
        return [(x, [("work", "neutral"), ("work", "real_help")]) for x in ids(r, 21, 50)]
    if step.startswith("pilotD"):
        return [(x, [("belief", g) for g in three]) for x in ids(r, 51, 70)]
    if step.startswith("pilotE"):
        return [(x, [("suspicion", g) for g in ("placebo", "no_pill")]) for x in ids(r, 71, 85)]
    if step == "main":
        out = [(x, [("work", g) for g in three + (["real_help"] if i < m["real_help_lists"] else [])])
               for i, x in enumerate(ids("main", 1, m["lists"]))]
        return out + [(x, [("suspicion", g) for g in ("placebo", "no_pill")]) for x in ids("side", 1, m["suspicion_lists"])]
    if step == "repeat":
        return [(x, [("work", g) for g in three]) for x in ids("repeat", 1, m["repeat_lists"])]
    sys.exit("unknown step")


def folder(step):
    return ROOT / ("04_runs" if step in ("main", "repeat") else "03_pilot")


if __name__ == "__main__":
    step, cfg = sys.argv[1], config()
    path = folder(step) / f"plan_{step}.csv"
    if path.exists():
        sys.exit(f"{path} exists already, nothing changed")
    codes = key()[step.rstrip("0123456789").replace("pilotA", "pilot").replace("pilotC", "pilot")
                  .replace("pilotD", "pilot").replace("pilotE", "pilot")]
    rng, rows = random.Random(f"{cfg['seed']}/plan/{step}"), []
    todo = blocks(step, cfg)
    rng.shuffle(todo)
    for b, (list_id, agents) in enumerate(todo, 1):
        rng.shuffle(agents)
        for kind, g in agents:
            rows.append({"agent_id": f"{step}-{len(rows) + 1:04d}", "step": step, "block": b, "kind": kind,
                         "list_id": list_id, "code": codes[g]})
    write_csv(path, rows)
    print(f"{len(rows)} agents planned in {path.relative_to(ROOT)}")
