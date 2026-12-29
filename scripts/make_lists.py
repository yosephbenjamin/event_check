"""Make event lists with emails and planted mistakes.

Usage: python3 scripts/make_lists.py SET COUNT     e.g. main 200, repeat 100, p1 50
Writes 02_materials/lists/SET/SET-001.json ... Same config and set name give the same lists.
Every value in the list and in the emails comes from here, so the answer key is exact.
"""
import json
import random
import sys
from datetime import date

from common import LISTS, config

ROOMS = ["Kuusi Hall", "Harbour Loft", "Lantern Room", "Granite Studio", "Tide Room", "Juniper Hall",
         "Copper Attic", "Signal Room", "Birch Gallery", "Anchor Studio", "Skylight Room", "Ember Hall"]
TOPICS = ["Climate Tech", "Fintech", "Health Data", "Robotics", "Deep Tech", "Creator Economy", "Food Systems",
          "Cyber Security", "Mobility", "Open Source", "Energy Storage", "Space Tech", "Language AI", "Ocean Tech",
          "Construction Tech", "Education", "Gaming", "Hardware", "Legal Tech", "Circular Materials"]
FORMATS = ["Breakfast", "Founder Lunch", "Investor Mixer", "Roundtable", "Demo Hour", "Workshop", "Fireside Chat",
           "Reception", "Pitch Session", "Meetup", "Office Hours", "Networking Drinks"]
SYL_A = ["Vel", "Tarn", "Osk", "Brim", "Quor", "Lumb", "Hest", "Zev", "Pell", "Dov", "Yrs", "Mirk", "Fenn", "Gall",
         "Nux", "Ruv", "Skel", "Wend", "Jarn", "Koiv"]
SYL_B = ["orra", "ettiq", "unde", "avix", "ilo", "ombe", "andry", "ulta", "erno", "isk", "ovar", "ennet", "agra", "yndle"]
SUFFIX = ["", "", " Labs", " Partners", " Ventures", " Collective", " Systems", " Oy", " Group", " Works"]
FIRST = ["Aino", "Eero", "Liisa", "Teemu", "Noora", "Jonas", "Petra", "Samir", "Ingrid", "Mateo", "Hanna", "Oskar",
         "Leila", "Viktor", "Sofia", "Daniel", "Amara", "Kasper", "Elena", "Rasmus", "Mina", "Tobias", "Julia", "Arvid"]
LAST = ["Harjula", "Lindqvarn", "Ovaskari", "Brenholt", "Santorel", "Kivimaro", "Dahlroth", "Meskanen", "Torvald",
        "Achterby", "Raunivaara", "Costrini", "Nyfeldt", "Pellonmaa", "Varga-Holm", "Sundgaard", "Iskander", "Wrenfield"]
SUBJECTS = ["{t}", "Booking: {t}", "Side event booking, {t}", "{t} at Northbeam", "Details for {t}", "Our side event: {t}"]

GREET = ["Hi Marika,", "Hello Northbeam team,", "Hi there,", "Hei Marika,", "Good morning,", "Dear Marika,", "Hello,"]
OPEN = [
    "Thanks for the quick call last week, it helped us a lot.",
    "Sorry for the slow reply, half the office has been down with a cold.",
    "We're really pleased to be part of the side programme this year.",
    "I've taken this over from a colleague who has just gone on parental leave, so bear with me if I repeat something.",
    "As promised, here is everything for our side event in one place.",
    "It was lovely to meet you at the partner coffee, and thank you for the patience with our questions.",
    "I finally got an answer from everyone on our side, so here we go.",
    "Hope the preparations are going well and that you're getting some sleep.",
]
ABOUT = [
    "The event is called {t}, and it's mostly aimed at people who already know the field.",
    "This is about {t}, which we've been planning with two of our portfolio teams.",
    "We're calling it {t}. The idea is short talks first and plenty of time to talk afterwards.",
    "Our event is {t}, and we'd like to keep the mood relaxed.",
    "{t} is the working title and I think it will stay that way.",
]
DATE_ = ["We'd like to do it on {d}.", "The day we agreed on internally is {d}.", "Please put us down for {d}.",
         "It works best for our speakers on {d}.", "Our date is {d}."]
TIME = ["We'll run from {s} to {e}.", "Doors open to guests at {s} and we finish at {e}.",
        "The programme starts at {s} and ends at {e}.", "The slot we need is {s}\u2013{e}.",
        "We start at {s} and it takes {dur} in all."]
ROOM = ["{r} would be perfect for us.", "For the space, please book {r}.", "We loved {r} when we visited, so that's the one we want.",
        "The room we're after is {r}.", "On the room: {r}, as we discussed."]
GUESTS = ["We're expecting {g} guests.", "The guest list stands at {g} people.", "Please plan for {g} guests.",
          "There will be {g} people attending.", "Our headcount is {g} guests."]
COMBI = ["Could you book {r} for us on {d}?", "We'd like {r} on {d}, please."]
EXTRA = [
    "Our own crew of {n} will come a bit earlier to set things up, and they don't need chairs.",
    "We'll bring two roll-up banners and a small demo table.",
    "Last year we ended up with around {m} at a similar evening in Tampere, and the coffee ran out.",
    "A few people are vegetarian and one has a nut allergy, but I'll send that to the caterer myself.",
    "Is there a coat rack nearby? It tends to rain sideways at that time of year.",
    "One of our speakers flies in the night before and may ask you about parking.",
    "We'd need a projector and {n} microphones, handheld if possible.",
    "The invoice should go to our finance team, and I'll send the reference separately.",
    "We're still arguing about the playlist, so ignore anything my colleagues send you about music.",
    "If somebody could show us how the lights work on the day, that would be great.",
    "Our designer will send the logo in the right format by the end of the week.",
    "We'd rather not have the session filmed, as a few of the founders are still in stealth.",
    "I tried to add this in the partner portal, but it logged me out twice.",
    "We'll print the name badges ourselves.",
]
CH_DATE = ["One change since I started writing this: we have to move from {old} to {d}.",
           "Actually, my colleague has just told me that {old} no longer works for our main speaker, so please make it {d}."]
CH_TIME = ["Small correction after checking with our host: the time is now from {s} to {e}.",
           "PS. The timing has just shifted on our side. It will be from {s} to {e} after all, everything else stays."]
CH_ROOM = ["Oh, and scratch what I said about {old}. The team prefers {r}.",
           "PS. We talked it over at lunch and would like to swap {old} for {r}."]
CH_GUESTS = ["Update before I send this: the sign-ups moved again this morning, so the final number is {g} guests.",
             "PS. I've just seen the latest sign-ups and we should say {g} guests instead."]
CLOSE = ["Let me know if anything is missing.", "Shout if you need more from us.", "Thanks a lot for the help!",
         "Looking forward to it.", "That should be all from our side.", "Call me if it's easier to talk it through."]
BYE = ["Best,", "Kind regards,", "Cheers,", "Terveisin,", "All the best,", "Thanks,"]
DUR = {60: "one hour", 90: "an hour and a half", 120: "two hours", 150: "two and a half hours", 180: "three hours"}


def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def say_date(d, rng):
    x = date.fromisoformat(d)
    return rng.choice([f"{x:%A} {x.day} October", f"{x:%a} {x.day} October", f"{x.day} October", f"{x:%A} the {x.day}th"])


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
        by = rng.choice([-60, -30, 30, 60])
        w["start"], w["end"] = v["start"] + by, v["end"] + by
    elif kind == "room":
        w["room"] = rng.choice([r for r in rooms if r != v["room"]])
    else:
        w["guests"] = v["guests"] + rng.choice([-20, -15, -10, -8, -5, 5, 8, 10, 15, 20])
    return w


def usable(v, rooms):
    r = rooms[v["room"]]
    return v["start"] >= 8 * 60 and v["end"] <= r["closes"] and 10 <= v["guests"] <= r["capacity"]


def write_email(rng, ev, truth, first_said, changed, sender, partner):
    """The email states first_said, then (if changed) the change that leads to truth."""
    f = first_said
    t = ev["title"]
    d = say_date(f["date"], rng)
    facts = []
    if rng.random() < 0.3:
        facts.append(rng.choice(COMBI).format(r=f["room"], d=d))
    else:
        facts += [rng.choice(DATE_).format(d=d), rng.choice(ROOM).format(r=f["room"])]
    facts.append(rng.choice(TIME).format(s=hhmm(f["start"]), e=hhmm(f["end"]), dur=DUR[f["end"] - f["start"]]))
    facts.append(rng.choice(GUESTS).format(g=f["guests"]))
    rng.shuffle(facts)
    extra = [x.format(n=rng.randrange(2, 7), m=rng.randrange(25, 90)) for x in rng.sample(EXTRA, rng.randrange(2, 5))]
    cut = rng.randrange(1, len(facts))
    k = rng.randrange(0, len(extra))
    para1 = [rng.choice(OPEN), rng.choice(ABOUT).format(t=t)] + facts[:cut]
    para2 = extra[:k] + facts[cut:] + extra[k:]
    parts = [rng.choice(GREET), " ".join(para1), " ".join(para2)]
    if changed:
        s = {"date": CH_DATE, "time": CH_TIME, "room": CH_ROOM, "guests": CH_GUESTS}[changed]
        old = say_date(f["date"], rng) if changed == "date" else f["room"]
        parts.append(rng.choice(s).format(old=old, d=say_date(truth["date"], rng), s=hhmm(truth["start"]),
                                          e=hhmm(truth["end"]), r=truth["room"], g=truth["guests"]))
    parts += [rng.choice(CLOSE), f"{rng.choice(BYE)}\n{sender}\n{partner}"]
    return "\n\n".join(parts)


def try_list(rng, list_id, cfg, wording):
    job, days = cfg["job"], cfg["job"]["days"]
    n = job["events"]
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
                if first["start"] < 480 or first["guests"] < 10:
                    return None
        listed.append(w)
        sender = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
        emails.append({"event": v["id"], "sender": sender, "partner": v["partner"], "change": changed or "",
                       "subject": rng.choice(SUBJECTS).format(t=v["title"]),
                       "body": write_email(rng, v, v, first, changed, sender, v["partner"])})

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
