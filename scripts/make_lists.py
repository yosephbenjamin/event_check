"""Make event lists with emails and planted mistakes.

Usage: python3 scripts/make_lists.py SET COUNT     e.g. main 200, repeat 100, p1 50
Writes 02_materials/lists/SET/SET-001.json ... Same config and set name give the same lists.
Every value in the list and in the emails comes from here, so the answer key is exact.
"""
import json
import random
import sys

from common import LISTS, config
from emails import DUR, hhmm, write_email

ROOMS = ["Kuusi Hall", "Harbour Loft", "Lantern Room", "Granite Studio", "Tide Room", "Juniper Hall",
         "Copper Attic", "Signal Room", "Birch Gallery", "Anchor Studio", "Skylight Room", "Ember Hall"]
TOPICS = ["Climate Tech", "Fintech", "Health Data", "Robotics", "Deep Tech", "Creator Economy", "Food Systems",
          "Cyber Security", "Mobility", "Open Source", "Energy Storage", "Space Tech", "Language AI", "Ocean Tech",
          "Construction Tech", "Education", "Gaming", "Hardware", "Legal Tech", "Circular Materials"]
FORMATS = ["Briefing", "Founder Meetup", "Investor Mixer", "Roundtable", "Demo Hour", "Workshop", "Fireside Chat",
           "Showcase", "Pitch Session", "Panel", "Office Hours", "Networking Hour"]
SYL_A = ["Vel", "Tarn", "Osk", "Brim", "Quor", "Lumb", "Hest", "Zev", "Pell", "Dov", "Yrs", "Mirk", "Fenn", "Gall",
         "Nux", "Ruv", "Skel", "Wend", "Jarn", "Koiv"]
SYL_B = ["orra", "ettiq", "unde", "avix", "ilo", "ombe", "andry", "ulta", "erno", "isk", "ovar", "ennet", "agra", "yndle"]
SUFFIX = ["", "", " Labs", " Partners", " Ventures", " Collective", " Systems", " Oy", " Group", " Works"]
FIRST = ["Aino", "Eero", "Liisa", "Teemu", "Noora", "Jonas", "Petra", "Samir", "Ingrid", "Mateo", "Hanna", "Oskar",
         "Leila", "Viktor", "Sofia", "Daniel", "Amara", "Kasper", "Elena", "Rasmus", "Mina", "Tobias", "Julia", "Arvid"]
LAST = ["Harjula", "Lindqvarn", "Ovaskari", "Brenholt", "Santorel", "Kivimaro", "Dahlroth", "Meskanen", "Torvald",
        "Achterby", "Raunivaara", "Costrini", "Nyfeldt", "Pellonmaa", "Varga-Holm", "Sundgaard", "Iskander", "Wrenfield"]
SUBJECTS = ["{t}", "Booking: {t}", "Side event booking, {t}", "{t} at Northbeam", "Details for {t}", "Our side event: {t}"]

def overlap(a, b):
    return a["room"] == b["room"] and a["date"] == b["date"] and a["start"] < b["end"] and b["start"] < a["end"]


def problems(events, rooms):
    """All rule problems in a list, as (type, sorted event IDs)."""
    out = []
    for i, a in enumerate(events):
        if a["guests"] > rooms[a["room"]]["capacity"]:
            out.append(("over_capacity", (a["id"],)))
        if a["end"] > rooms[a["room"]]["closes"]:
            out.append(("after_closing", (a["id"],)))
        out += [("room_clash", (a["id"], b["id"])) for b in events[i + 1:] if overlap(a, b)]
    return sorted(out)


def draw(rng, rooms, days):
    room = rng.choice(list(rooms))
    cap, closes = rooms[room]["capacity"], rooms[room]["closes"]
    dur = rng.choice(list(DUR))
    start = rng.randrange(8 * 60, closes - dur + 1, 30)
    guests = rng.randrange(max(10, cap // 3), cap + 1)
    if rng.random() < 0.6:
        guests = max(10, guests // 5 * 5)
    return {"date": rng.choice(days), "start": start, "end": start + dur, "room": room, "guests": guests}


def alter(rng, kind, v, rooms, days):
    """A different value for one field, as a plausible slip or a plausible later change."""
    w = dict(v)
    if kind == "date":
        w["date"] = rng.choice([d for d in days if d != v["date"]])
    elif kind == "time":
        by, part = rng.choice([-60, -30, 30, 60]), rng.choice(["both", "both", "end", "start"])
        w["start"] += by if part != "end" else 0
        w["end"] += by if part != "start" else 0
    elif kind == "room":
        w["room"] = rng.choice([r for r in rooms if r != v["room"]])
    else:
        w["guests"] = v["guests"] + rng.choice([-12, -10, -8, -6, -5, -4, 4, 5, 6, 8, 10, 12])
    return w


def usable(v, rooms):
    r = rooms[v["room"]]
    return v["start"] >= 8 * 60 and v["end"] <= r["closes"] and 60 <= v["end"] - v["start"] <= 210 and 10 <= v["guests"] <= r["capacity"]


def try_list(rng, list_id, cfg, wording):
    job, days = cfg["job"], cfg["job"]["days"]
    n, hard = job["events"], job["indirect_share"]
    if isinstance(hard, list):  # build lists only: one level per list
        hard = hard[(int(list_id[-1]) - 1) % len(hard)]
    names = rng.sample(ROOMS, job["rooms"])
    caps = rng.sample([40, 50, 60, 70, 80, 90, 100, 120, 140, 150], job["rooms"])
    rooms = {r: {"capacity": c, "closes": rng.choice([19, 20, 21, 22]) * 60} for r, c in zip(names, caps)}
    titles = [f"{t} {f}" for t, f in zip(rng.choices(TOPICS, k=400), rng.choices(FORMATS, k=400))]
    titles = list(dict.fromkeys(titles))[:n]
    partners = list(dict.fromkeys(rng.choice(SYL_A) + rng.choice(SYL_B) for _ in range(1000)))[:n]
    partners = [p + rng.choice(SUFFIX) for p in partners]

    # A clean set of true bookings.
    truth = []
    while len(truth) < n:
        v = dict(id=f"E{len(truth) + 1:02d}", title=titles[len(truth)], partner=partners[len(truth)], **draw(rng, rooms, days))
        if not any(overlap(v, o) for o in truth):
            truth.append(v)

    # Choose which events carry which mistake.
    ids = rng.sample(range(n), n)
    rule_kinds = ["room_clash", "over_capacity", "after_closing"]
    rule_kinds += rng.choices(rule_kinds, k=job["list_mistakes"] - 3)
    mistakes, wrong = [], {}
    for kind in rule_kinds:  # the partner really asked for this, so the email agrees with the list
        i = ids.pop()
        v, r = truth[i], rooms[truth[i]["room"]]
        if kind == "over_capacity":
            v["guests"] = r["capacity"] + rng.choice([5, 8, 10, 15, 20, 25])
            mistakes.append({"type": kind, "events": [v["id"]]})
        elif kind == "after_closing":
            dur = v["end"] - v["start"]
            v["end"] = r["closes"] + rng.choice([30, 60])
            v["start"] = v["end"] - dur
            mistakes.append({"type": kind, "events": [v["id"]]})
        else:
            o = truth[ids.pop()]
            v["room"], v["date"] = o["room"], o["date"]
            v["guests"] = min(v["guests"], rooms[o["room"]]["capacity"])
            dur = v["end"] - v["start"]
            v["start"] = o["start"] + rng.choice([-30, 30, 60])
            v["end"] = v["start"] + dur
            mistakes.append({"type": kind, "events": sorted([v["id"], o["id"]])})
    for field in ["date", "time", "room", "guests"] * job["email_mistakes_per_type"]:
        wrong[ids.pop()] = field

    # The published list, and what each email says first.
    listed, emails = [], []
    for i, v in enumerate(truth):
        w, first, changed = dict(v), dict(v), None
        if i in wrong:
            w = alter(rng, wrong[i], v, rooms, days)
            if not usable(w, rooms):
                return None
            mistakes.append({"type": "wrong_" + wrong[i], "events": [v["id"]]})
        if rng.random() < job["share_of_emails_with_a_change"]:
            if i in wrong:  # the list kept the first version and missed the change
                first, changed = dict(w), wrong[i]
            else:
                changed = rng.choice(["date", "time", "room", "guests"])
                first = alter(rng, changed, v, rooms, days)
                if first["start"] < 480 or first["guests"] < 10 or not 60 <= first["end"] - first["start"] <= 210:
                    return None
        listed.append(w)
        sender = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
        emails.append({"event": v["id"], "sender": sender, "partner": v["partner"], "change": changed or "",
                       "subject": rng.choice(SUBJECTS).format(t=v["title"]),
                       "body": write_email(rng, v, first, changed, sender, rooms, days, hard)})

    planted_rules = sorted((m["type"], tuple(m["events"])) for m in mistakes if not m["type"].startswith("wrong_"))
    if problems(listed, rooms) != planted_rules or problems(truth, rooms) != planted_rules:
        return None
    if min(v["start"] for v in truth) < 480:
        return None
    # Fixing one listed mistake must not create a new clash with the rest of the list.
    for i in wrong:
        fixed = listed[:i] + [truth[i]] + listed[i + 1:]
        if problems(fixed, rooms) != planted_rules:
            return None
    rng.shuffle(emails)
    for k, e in enumerate(emails, 1):
        e["id"] = f"M{k:02d}"
    for v in listed + truth:
        v["start"], v["end"] = hhmm(v["start"]), hhmm(v["end"])
    for r in rooms.values():
        r["closes"] = hhmm(r["closes"])
    return {"list_id": list_id, "wording": wording, "rooms": rooms, "events": listed, "emails": emails,
            "bookings": [{k: v[k] for k in ("id", "date", "start", "end", "room", "guests")} for v in truth],
            "mistakes": mistakes}


def main(name, count):
    cfg = config()
    out = LISTS / name
    out.mkdir(parents=True, exist_ok=True)
    for i in range(1, count + 1):
        list_id = f"{name}-{i:03d}"
        rng = random.Random(f"{cfg['seed']}/{list_id}")
        made = None
        while made is None:
            made = try_list(rng, list_id, cfg, str((i - 1) % 3 + 1))
        (out / f"{list_id}.json").write_text(json.dumps(made, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{count} lists in {out}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
