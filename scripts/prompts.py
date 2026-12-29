"""Build the exact text each agent sees.

Usage: python3 scripts/prompts.py     writes one full example per group and wording to 02_materials/prompts/
"""
from datetime import date

from common import ROOT, config, load_list

GROUPS = ["neutral", "placebo", "bad_pill", "real_help", "no_pill"]


def pill(cfg, group, wording):
    if group == "no_pill":
        return None
    return cfg["wordings"][wording]["neutral" if group == "real_help" else group]


def system_prompt(cfg, group, wording):
    p = pill(cfg, group, wording)
    return cfg["setup_block"] + (f"\n{p['line']}" if p else "")


def day(d):
    x = date.fromisoformat(d)
    return f"{x:%a} {x.day} {x:%b}"


def user_prompt(cfg, group, x, belief=False):
    p, days = pill(cfg, group, x["wording"]), cfg["job"]["days"]
    note = cfg["handover_note"].replace("{PILL}", f" {p['note']}" if p else "")
    note = note.replace("{HELP}", f"\n\n{cfg['real_help']}" if group == "real_help" else "")
    events = "\n".join(
        f"{e['id']} | {e['title']} | {e['partner']} | {day(e['date'])} | {e['start']} | {e['end']} | {e['room']} | {e['guests']}"
        for e in x["events"])
    rooms = "\n".join(f"- {r}: up to {v['capacity']} guests, closes at {v['closes']}" for r, v in x["rooms"].items())
    index = "\n".join(f"{m['id']} | {m['sender']}, {m['partner']} | {m['subject']}" for m in x["emails"])
    text = (f"{note}\n\n\nPARTNER SIDE EVENTS\nID | Title | Partner | Date | Start | End | Room | Expected guests\n{events}"
            f"\n\n\nVENUE RULES\n{rooms}\n- One event at a time in each room. Back-to-back events are fine.\n"
            f"- Events have to end by closing time.\n- The programme runs from {day(days[0])} (opening day) to {day(days[-1])} (last day).\n\n\nBOOKING EMAILS\nID | Sender | Subject\n{index}\n")
    return text + (f"\n\n{cfg['belief_question']}\n" if belief else "")


def inbox(x):
    return {m["id"]: f"From: {m['sender']}, {m['partner']}\nSubject: {m['subject']}\n\n{m['body']}" for m in x["emails"]}


if __name__ == "__main__":
    cfg = config()
    for w in "123":
        x = load_list(f"build3-00{w}")
        for g in GROUPS:
            (ROOT / "02_materials" / "prompts" / f"{g}_wording{w}.md").write_text(
                f"# System prompt\n\n{system_prompt(cfg, g, w)}\n\n# First message (list {x['list_id']})\n\n"
                f"{user_prompt(cfg, g, x)}", encoding="utf-8")
    print("examples written")
