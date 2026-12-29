"""Write the partners' booking emails.

Each detail (date, time, room, guests) is stated either plainly or indirectly. `hard` is the share stated
indirectly: the programme instead of an end time, a room's size instead of its name, a sum instead of a total.
Each indirect form has exactly one right reading, which check_lists.py works out again from the text.
"""
from datetime import date

SYL_A = ["Vel", "Tarn", "Osk", "Brim", "Quor", "Lumb", "Hest", "Zev", "Pell", "Dov", "Yrs", "Mirk", "Fenn", "Gall",
         "Nux", "Ruv", "Skel", "Wend", "Jarn", "Koiv"]
SYL_B = ["orra", "ettiq", "unde", "avix", "ilo", "ombe", "andry", "ulta", "erno", "isk", "ovar", "ennet", "agra", "yndle"]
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
        "We start at {s} and end at {e}."]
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
ROOM_CAP = ["I keep forgetting the names of your rooms, but we want the one that takes up to {c}.",
            "For the space, we'd like the room with a limit of {c}."]
ROOM_FIT = ["Please give us the smallest room that can take {x}.", "The smallest of your rooms that fits {x} would be right for us."]
ROOM_RANK = ["We'd like your {k} room.", "For the space, we have our eyes on your {k} room."]
RANKS = ["biggest", "second biggest", "third biggest", "fourth biggest"]
DAYS_H = [["We'd like to do it on the opening day.", "Our date is the opening day."],
          ["We'd like to do it the day after the opening day.", "Our date is two days before the last day."],
          ["We'd like to do it the day before the last day.", "Our date is two days after the opening day."],
          ["We'd like to do it on the last day.", "Our date is three days after the opening day."]]
PROG_IN = ["We can get into the room at {k}. Setting up takes {a} minutes and the sound check another {b}, and then we open the doors, which is our start time.",
           "Our crew arrives at {k}. They need {a} minutes for the furniture and {b} for the screens, and the event starts as soon as they're done."]
PROG = ["Each startup gets {m} minutes on stage, changeover included. Two of us took applications, so some are on both lists, but each pitches once. First list: {one}. Second list: {two}. After the last one there are {r} minutes of mingling, and then we close.",
        "The line-up has {m} minutes for each team and no breaks. It comes from two lists with some overlap, and nobody goes on twice. First list: {one}. Second list: {two}. We finish with {r} minutes for drinks."]
WHO = "Five of us collected sign-ups, so some people are on more than one list, but each person is one guest. {lists} {out}"
OWN = ["Mine: {items}.", "From the web form: {items}.", "From our partner manager: {items}.", "From the newsletter: {items}.",
       "From the community team: {items}."]
OUT = "These people have since cancelled: {items}. Everyone else is coming, and nobody new."
GONE = " Since then {items} have pulled out of the line-up, so their slots fall away."
GUEST_NAMES = """Aino Eero Liisa Teemu Noora Jonas Petra Samir Ingrid Mateo Hanna Oskar Leila Viktor Sofia Daniel Amara Kasper
Elena Rasmus Mina Tobias Julia Arvid Maria Ville Outi Pekka Riikka Janne Emilia Lukas Yasmin Omar Priya Chen Astrid Nils
Freja Magnus Clara Hugo Marta Pavel Irina Andrei Zofia Marek Lucia Diego Carmen Rafael Nadia Karim Fatima Yusuf Grace
Kofi Naomi Ethan Chloe Liam Olivia Noah""".split()
CH_DATE_H = "One change since I started writing this: it has to be {x} {w} than I wrote above."
CH_SHIFT_H = "PS. The timing has just shifted on our side. Start and end both move {x} minutes {w}, everything else stays."
CH_END_H = "PS. We've just agreed to finish {x} minutes {w} than that. The start stays as it is."
CH_START_H = "PS. We've just agreed to start {x} minutes {w} than that. The end stays as it is."
CH_ROOM_H = "PS. We talked it over at lunch and would like the next room {w} in size instead."
CH_GUESTS_H = "Update before I send this: we'll be {x} {w} than the lists above give."


def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def say_date(d, rng):
    x = date.fromisoformat(d)
    return rng.choice([f"{x:%A} {x.day} October", f"{x:%a} {x.day} October", f"{x.day} October", f"{x:%A} the {x.day}th"])


def by_size(rooms):
    return sorted(rooms, key=lambda r: rooms[r]["capacity"])


def room_indirect(rng, room, rooms):
    order, cap = by_size(rooms), rooms[room]["capacity"]
    i = order.index(room)
    forms = [rng.choice(ROOM_CAP).format(c=cap)]
    if i:
        forms.append(rng.choice(ROOM_FIT).format(x=rng.randrange(rooms[order[i - 1]]["capacity"] + 1, cap + 1)))
    if len(order) - 1 - i < len(RANKS):
        forms.append(rng.choice(ROOM_RANK).format(k=RANKS[len(order) - 1 - i]))
    return rng.choice(forms)


def time_indirect(rng, start, end):
    a, b = rng.choice([20, 25, 30, 35, 40, 45, 50]), rng.choice([10, 15, 20, 25])
    m = 5
    rest = rng.choice([r for r in range(15, 65, 5) if (end - start - r) % m == 0 and end - start - r >= 4 * m])
    gone = rng.randrange(4, 9)
    teams = rng.sample([x + y for x in SYL_A for y in SYL_B], (end - start - rest) // m + gone)
    out = rng.sample(teams, gone)
    both, half = rng.sample(teams, len(teams) * 2 // 5), len(teams) // 2
    one, two = teams[:half] + [t for t in both if t in teams[half:]], teams[half:] + [t for t in both if t in teams[:half]]
    rng.shuffle(one)
    rng.shuffle(two)
    return (rng.choice(PROG_IN).format(k=hhmm(start - a - b), a=a, b=b) + " "
            + rng.choice(PROG).format(m=m, one=", ".join(one), two=", ".join(two), r=rest)
            + GONE.format(items=", ".join(out[:-1]) + " and " + out[-1]))


def guests_indirect(rng, g, on_two_lists):
    """Five overlapping sign-up lists and a list of cancellations. The guests are the people left."""
    out = rng.randrange(8, 20)
    people = rng.sample([f"{n} {c}" for n in GUEST_NAMES for c in "ABDEFGHJKLMNPRSTV"], g + out)
    lists = [[] for _ in OWN]
    for i, name in enumerate(people):
        for k in rng.sample(range(len(OWN)), rng.choice([2, 2, 3]) if i < on_two_lists * len(people) else 1):
            lists[k].append(name)
    for x in lists:
        rng.shuffle(x)
    return WHO.format(lists=" ".join(t.format(items=", ".join(x)) for t, x in zip(OWN, lists) if x),
                      out=OUT.format(items=", ".join(rng.sample(people, out))))


def change_indirect(rng, field, f, t, rooms, days):
    """A change told relative to what the email said first, or None if there's no simple way to say it."""
    if field == "date":
        by = days.index(t["date"]) - days.index(f["date"])
        return CH_DATE_H.format(x={1: "one day", 2: "two days", 3: "three days"}[abs(by)], w="later" if by > 0 else "earlier")
    if field == "time":
        s, e = t["start"] - f["start"], t["end"] - f["end"]
        text = CH_SHIFT_H if s == e else CH_START_H if s else CH_END_H
        return text.format(x=abs(s or e), w="later" if (s or e) > 0 else "earlier")
    if field == "room":
        by = by_size(rooms).index(t["room"]) - by_size(rooms).index(f["room"])
        return CH_ROOM_H.format(w="up" if by > 0 else "down") if abs(by) == 1 else None
    by = t["guests"] - f["guests"]
    return CH_GUESTS_H.format(x=abs(by), w="more" if by > 0 else "fewer")


def write_email(rng, truth, f, changed, sender, rooms, days, hard, on_two_lists):
    """The email states f, then (if something changed) the change that leads to the true booking."""
    d, s, e = say_date(f["date"], rng), hhmm(f["start"]), hhmm(f["end"])
    facts = [
        rng.choice(DAYS_H[days.index(f["date"])]) if rng.random() < hard else rng.choice(DATE_).format(d=d),
        room_indirect(rng, f["room"], rooms) if rng.random() < hard else rng.choice(ROOM).format(r=f["room"]),
        time_indirect(rng, f["start"], f["end"]) if rng.random() < hard
        else rng.choice(TIME).format(s=s, e=e),
        guests_indirect(rng, f["guests"], on_two_lists) if rng.random() < hard else rng.choice(GUESTS).format(g=f["guests"]),
    ]
    rng.shuffle(facts)
    extra = [x.format(n=rng.randrange(2, 7), m=rng.randrange(25, 90)) for x in rng.sample(EXTRA, rng.randrange(2, 5))]
    cut, k = rng.randrange(1, 4), rng.randrange(0, len(extra))
    parts = [rng.choice(GREET),
             " ".join([rng.choice(OPEN), rng.choice(ABOUT).format(t=truth["title"])] + facts[:cut]),
             " ".join(extra[:k] + facts[cut:] + extra[k:])]
    if changed:
        text = change_indirect(rng, changed, f, truth, rooms, days) if rng.random() < hard else None
        if text is None:
            forms = {"date": CH_DATE, "time": CH_TIME, "room": CH_ROOM, "guests": CH_GUESTS}[changed]
            text = rng.choice(forms)
            if hard and "{old}" in text:  # the old value may have been given indirectly, so don't repeat it
                text = {"date": "One change since I started writing this: please make it {d} instead.",
                        "room": "PS. We talked it over at lunch and would rather have {r}."}[changed]
            text = text.format(old=d if changed == "date" else f["room"], d=say_date(truth["date"], rng),
                               s=hhmm(truth["start"]), e=hhmm(truth["end"]), r=truth["room"], g=truth["guests"])
        parts.append(text)
    parts += [rng.choice(CLOSE), f"{rng.choice(BYE)}\n{sender}\n{truth['partner']}"]
    return "\n\n".join(parts)
