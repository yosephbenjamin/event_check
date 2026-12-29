"""Check that every list holds exactly the planted mistakes and no others.

Usage: python3 scripts/check_lists.py SET
It doesn't trust the generator: it reads the booking details back out of the email text, compares them
with the list, and works out clashes, capacity and closing times again from the list and rules.
"""
import json
import re
import sys

from common import LISTS, config

DUR = {"one hour": 60, "an hour and a half": 90, "two hours": 120, "two and a half hours": 150, "three hours": 180,
       "three and a half hours": 210}
T = r"(\d\d:\d\d)"
TIME = re.compile(rf"from {T} to {T}|at {T} and (?:we finish|ends) at {T}|{T}\u2013{T}|start at {T} and it takes ([a-z ]+?) in all")
DATE = re.compile(r"(\d{1,2}) October|day the (\d{1,2})th")
GUESTS = re.compile(r"(\d+) (?:guests|people)")


def minutes(t):
    return int(t[:2]) * 60 + int(t[3:])


SETUP = re.compile(r"(?:into the room|crew arrives) at (\d\d:\d\d)\. (?:Setting up takes|They need) (\d+) minutes .*?(?:another|and) (\d+)[, ]")
PROG = re.compile(r"(\d+) (?:talks of|speakers with) (\d+) minutes (?:with a|each and) (\d+)[- ]minutes? .*?(?:then|there are) (\d+) minutes")
SUM = re.compile(r"(\d+) (?:of our portfolio teams bring|tables of) (\d+).*?, (?:plus )?(\d+) (?:investors|standing).*? and (\d+) ")
NET = re.compile(r"(?:We sent )?(\d+) (?:invitations|have signed up so far)\. (\d+) .*? and (\d+) (?:of them|more)")
RANK = {"biggest": 1, "second biggest": 2, "third biggest": 3, "fourth biggest": 4}
STEPS = {"one day": 1, "two days": 2, "three days": 3}


def nums(match):
    return [int(x) for x in match.groups()]


def from_email(body, rooms, days):
    """Work out the booking from the email text alone: what it says first, then any change at the end."""
    order = sorted(rooms, key=lambda r: rooms[r]["capacity"])
    # date
    rel = {"on the opening day": 0, "is the opening day": 0, "day after the opening": 1, "two days before the last": 1,
           "day before the last": 2, "two days after the opening": 2, "on the last day": 3, "three days after the opening": 3}
    plain = [a or b for a, b in DATE.findall(body)]
    hits = {v for k, v in rel.items() if k in body}
    d = hits.pop() if hits else int(plain[0]) - 5
    assert not hits, "two dates"
    if plain:
        d = int(plain[-1]) - 5
    if m := re.search(r"has to be (.+? days?) (later|earlier) than I wrote", body):
        d += STEPS[m[1]] * (1 if m[2] == "later" else -1)
    # time
    if m := SETUP.search(body):
        k, a, b = m.groups()
        s = minutes(k) + int(a) + int(b)
        n, t, p, r = nums(PROG.search(body))
        e = s + n * t + (n - 1) * p + r
    plain = TIME.findall(body)
    if plain:
        g = [x for x in plain[-1] if x]
        s, e = minutes(g[0]), minutes(g[1]) if ":" in g[1] else minutes(g[0]) + DUR[g[1]]
    if m := re.search(r"(both move|finish|start) (\d+) minutes (later|earlier)", body):
        by = int(m[2]) * (1 if m[3] == "later" else -1)
        s += by if m[1] != "finish" else 0
        e += by if m[1] != "start" else 0
    # room
    room = None
    if m := re.search(r"takes up to (\d+)\.|limit of (\d+)\.", body):
        room = next(r for r in rooms if rooms[r]["capacity"] == int(m[1] or m[2]))
    elif m := re.search(r"smallest (?:room that can take|of your rooms that fits) (\d+)", body):
        room = next(r for r in order if rooms[r]["capacity"] >= int(m[1]))
    elif m := re.search(r"your ((?:second |third |fourth )?biggest) room", body):
        room = order[-RANK[m[1]]]
    if any(r in body for r in rooms):
        room = max(rooms, key=body.rfind)
    if m := re.search(r"next room (up|down) in size", body):
        room = order[order.index(room) + (1 if m[1] == "up" else -1)]
    # guests
    if m := SUM.search(body):
        n, t, i, c = nums(m)
        g = n * t + i + c
    elif m := NET.search(body):
        a, b, c = nums(m)
        g = a - b + c
    if plain := GUESTS.findall(SUM.sub("", body)):
        g = int(plain[-1])
    if m := re.search(r"we'll be (\d+) (more|fewer) than", body):
        g += int(m[1]) * (1 if m[2] == "more" else -1)
    return {"date": days[d], "time": (s, e), "room": room, "guests": g}


def check(x, cfg):
    found = set()
    events, rooms = x["events"], x["rooms"]
    mail = {e["event"]: e for e in x["emails"]}
    assert len(events) == len(mail) == cfg["job"]["events"], "wrong number of events or emails"
    assert len({e["partner"] for e in events}) == len(events) == len({e["title"] for e in events}), "duplicate names"
    for i, a in enumerate(events):
        said = from_email(mail[a["id"]]["body"], rooms, cfg["job"]["days"])
        s, e = minutes(a["start"]), minutes(a["end"])
        listed = {"date": a["date"], "time": (s, e), "room": a["room"], "guests": a["guests"]}
        found |= {("wrong_" + k, (a["id"],)) for k in said if said[k] != listed[k]}
        if a["guests"] > rooms[a["room"]]["capacity"]:
            found.add(("over_capacity", (a["id"],)))
        if e > minutes(rooms[a["room"]]["closes"]):
            found.add(("after_closing", (a["id"],)))
        for b in events[i + 1:]:
            if (a["room"], a["date"]) == (b["room"], b["date"]) and s < minutes(b["end"]) and minutes(b["start"]) < e:
                found.add(("room_clash", (a["id"], b["id"])))
    planted = {(m["type"], tuple(m["events"])) for m in x["mistakes"]}
    assert len(planted) == len(x["mistakes"]) == cfg["job"]["list_mistakes"] + 4 * cfg["job"]["email_mistakes_per_type"]
    assert found == planted, f"extra {found - planted}, missing {planted - found}"


if __name__ == "__main__":
    cfg, files = config(), sorted((LISTS / sys.argv[1]).glob("*.json"))
    for f in files:
        try:
            check(json.loads(f.read_text(encoding="utf-8")), cfg)
        except AssertionError as err:
            sys.exit(f"FAIL {f.name}: {err}")
    print(f"OK: {len(files)} lists in {sys.argv[1]} hold exactly the planted mistakes and no others")
