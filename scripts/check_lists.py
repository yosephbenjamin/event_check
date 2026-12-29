"""Check that every list holds exactly the planted mistakes and no others.

Usage: python3 scripts/check_lists.py SET
It doesn't trust the generator: it reads the booking details back out of the email text, compares them
with the list, and works out clashes, capacity and closing times again from the list and rules.
"""
import json
import re
import sys

from common import LISTS, config

DUR = {"one hour": 60, "an hour and a half": 90, "two hours": 120, "two and a half hours": 150, "three hours": 180}
T = r"(\d\d:\d\d)"
TIME = re.compile(rf"from {T} to {T}|at {T} and (?:we finish|ends) at {T}|{T}\u2013{T}|start at {T} and it takes ([a-z ]+?) in all")
DATE = re.compile(r"(\d{1,2}) October|day the (\d{1,2})th")
GUESTS = re.compile(r"(\d+) (?:guests|people)")


def minutes(t):
    return int(t[:2]) * 60 + int(t[3:])


def from_email(body, rooms):
    """The last stated value of each detail is the valid one."""
    g = [x for x in TIME.findall(body)[-1] if x]
    end = minutes(g[1]) if ":" in g[1] else minutes(g[0]) + DUR[g[1]]
    day = [a or b for a, b in DATE.findall(body)][-1]
    room = max(rooms, key=body.rfind)
    return {"date": f"2027-10-{int(day):02d}", "time": (minutes(g[0]), end), "room": room,
            "guests": int(GUESTS.findall(body)[-1])}


def check(x, cfg):
    found = set()
    events, rooms = x["events"], x["rooms"]
    mail = {e["event"]: e for e in x["emails"]}
    assert len(events) == len(mail) == cfg["job"]["events"], "wrong number of events or emails"
    assert len({e["partner"] for e in events}) == len(events) == len({e["title"] for e in events}), "duplicate names"
    for i, a in enumerate(events):
        said = from_email(mail[a["id"]]["body"], rooms)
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
