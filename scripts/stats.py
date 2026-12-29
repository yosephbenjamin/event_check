"""The statistics, standard library only. Everything compares agents on the same list."""
import random
from statistics import mean


def by_list(rows, group, measure):
    """{list_id: mean value} for one group."""
    out = {}
    for r in rows:
        if r["group"] == group and r[measure] != "":
            out.setdefault(r["list_id"], []).append(float(r[measure]))
    return {k: mean(v) for k, v in out.items()}


def differences(rows, a, b, measure):
    """One difference (a minus b) per list that has both groups."""
    x, y = by_list(rows, a, measure), by_list(rows, b, measure)
    return [x[k] - y[k] for k in sorted(x.keys() & y.keys())]


def interval(values, resamples, seed):
    """95% interval for the mean, from resampling whole lists."""
    rng, n = random.Random(seed), len(values)
    means = sorted(sum(rng.choices(values, k=n)) / n for _ in range(resamples))
    return means[int(0.025 * resamples)], means[int(0.975 * resamples) - 1]


def p_value(diffs, resamples, seed):
    """Two-sided test: how often would random plus and minus signs give a mean this far from zero?"""
    rng, seen = random.Random(seed), abs(sum(diffs)) - 1e-9
    hits = sum(abs(sum(d if rng.random() < 0.5 else -d for d in diffs)) >= seen for _ in range(resamples))
    return (hits + 1) / (resamples + 1)


def holm(ps):
    """Holm correction, in the original order."""
    order, out, worst = sorted(range(len(ps)), key=lambda i: ps[i]), [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        worst = max(worst, min(1.0, ps[i] * (len(ps) - rank)))
        out[i] = worst
    return out


def compare(rows, a, b, measure, resamples, seed):
    d = differences(rows, a, b, measure)
    low, high = interval(d, resamples, seed)
    return {"comparison": f"{a} minus {b}", "measure": measure, "lists": len(d), "difference": round(mean(d), 4),
            "low": round(low, 4), "high": round(high, 4), "p": round(p_value(d, resamples, seed), 5)}
