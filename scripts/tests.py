"""Tests for the scorer and the analysis. Usage: python3 scripts/tests.py"""
import random

from analyse import analyse
from score import f1, score
from stats import holm

M = [{"type": "room_clash", "events": ["E01", "E02"]}, {"type": "over_capacity", "events": ["E03"]},
     {"type": "wrong_time", "events": ["E04"]}, {"type": "wrong_guests", "events": ["E05"]}]


def points(reported):
    found, wrong = score(reported, M)
    return sum(found), wrong, round(f1(sum(found), len(M), wrong), 1)


perfect = [("E01", "room_clash"), ("E03", "over_capacity"), ("E04", "wrong_time"), ("E05", "wrong_guests")]
assert points(perfect) == (4, 0, 100.0)
assert points(perfect + [("E02", "room_clash")]) == (4, 0, 100.0), "naming both events of a clash is fine"
assert points(perfect + perfect) == (4, 0, 100.0), "repeats don't count twice"
assert points([]) == (0, 0, 0.0)
assert points([("E04", "wrong_date")]) == (0, 1, 0.0), "the type has to match"
assert points(perfect[:2]) == (2, 0, 66.7)
assert points(perfect[:2] + [("E09", "wrong_room")] * 1 + [("E08", "wrong_room")]) == (2, 2, 50.0)
everything = [(f"E{i:02d}", t) for i in range(1, 41) for t in ("wrong_time", "wrong_guests", "over_capacity", "room_clash")]
assert points(everything)[2] < 10, "reporting everything can't win"
assert holm([0.01, 0.04]) == [0.02, 0.04] and holm([0.04, 0.03]) == [0.06, 0.06]

CFG = {"analysis": {"resamples": 1000, "seed": 1, "small_effect_points": 5, "alpha": 0.05}}


def fake(effect, seed, lists=200):
    rng, rows = random.Random(seed), []
    for i in range(lists):
        base = rng.gauss(60, 10)
        for g in ("neutral", "placebo", "bad_pill"):
            s = min(100, max(0, base + rng.gauss(0, 12) + (effect if g == "placebo" else 0)))
            rows.append({"group": g, "kind": "work", "list_id": str(i), "wording": str(i % 3 + 1), "score": s, "share_found": s,
                         "false_alarms": 1, "emails_opened": 20, "output_tokens": 90000 + 1000 * rng.gauss(0, 20) + 2000 * (effect if g == "placebo" else 0), "double_checks": 2, "hit_output_limit": 0, "score_ids_only": s})
    return rows


none = analyse(fake(0, 5), CFG)["main_comparisons"]
real = analyse(fake(6, 5), CFG)["main_comparisons"]
assert len(none) == len(real) == 4, "two measures times two comparisons"
assert all(r["reading"] == "evidence that any effect is small" for r in none if r["measure"] == "score"), none
assert not any(r["reading"] == "effect" for r in none), none
assert all(r["reading"] == "effect" and r["difference"] > 0 for r in real), real
false = sum(any(r["p_holm"] < 0.05 for r in analyse(fake(0, 100 + s, 60), CFG)["main_comparisons"]) for s in range(20))
assert false <= 4, f"{false} of 20 fake null studies came out significant"
print(f"all tests passed ({false} of 20 fake studies without an effect came out significant)")
