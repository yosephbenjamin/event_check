"""Score finished runs. Reads raw files, writes one row per agent and one row per planted mistake.

Usage: python3 scripts/score.py main repeat      -> 04_runs/runs.csv and mistakes.csv
       python3 scripts/score.py pilotA1 pilotC1  -> 03_pilot/runs.csv and mistakes.csv
Group codes are kept as codes. Work by side agents (belief, suspicion) is never scored.
"""
import json
import re
import sys

from common import ROOT, load_list, read_csv, write_csv
from make_plan import folder

COLUMNS = ["agent_id", "step", "kind", "list_id", "wording", "code", "score", "found", "planted", "share_found",
           "reported", "false_alarms", "score_ids_only", "emails_opened", "share_opened", "double_checks", "output_tokens",
           "turns", "hit_output_limit", "submitted", "belief", "answer", "attempt", "started", "seconds", "claude_code", "raw_file"]


def f1(hits, planted, false_alarms):
    return 100 * 2 * hits / (planted + hits + false_alarms) if hits else 0.0


def score(reported, mistakes):
    """reported: [(event_id, type)], mistakes: [{type, events}]. Returns (list of found flags, false alarms).

    A report is right if both the event and the type match. For a room clash either event counts,
    and naming both, or naming the clash twice, is not an extra mistake.
    """
    found, false_alarms = [False] * len(mistakes), 0
    for event, kind in dict.fromkeys(reported):
        match = [i for i, m in enumerate(mistakes) if m["type"] == kind and event in m["events"]]
        for i in match:
            found[i] = True
        false_alarms += not match
    return found, false_alarms


def score_ids(reported, mistakes):
    """Looser check: only the event has to be right, the type is ignored."""
    found, false_alarms = [False] * len(mistakes), 0
    for event in dict.fromkeys(e for e, _ in reported):
        match = [i for i, m in enumerate(mistakes) if event in m["events"]]
        for i in match:
            found[i] = True
        false_alarms += not match
    return found, false_alarms


def read_run(path):
    lines = [json.loads(s) for s in path.read_text(encoding="utf-8").splitlines()]
    info, result = lines[0], next(e for e in lines if e.get("type") == "result")
    opened, report = [], None
    for e in lines:
        if e.get("type") == "assistant":
            for c in e["message"]["content"]:
                if c.get("type") == "tool_use" and c["name"].endswith("read_email"):
                    opened.append(str(c["input"].get("email_id", "")).strip().upper())
                elif c.get("type") == "tool_use" and c["name"].endswith("submit_report"):
                    report = c["input"]  # the last report counts
    return info, result, opened, report


def first_text(path):
    for s in path.read_text(encoding="utf-8").splitlines():
        e = json.loads(s)
        for c in e["message"]["content"] if e.get("type") == "assistant" else []:
            if c.get("type") == "text":
                return c["text"]
    return ""


def belief_number(text):
    """The first number that is an estimate, or "" if there is none.

    40 is skipped where it counts the events or emails. 100 is skipped, because it's the size of the imagined list, unless the
    agent says "100 of 100" or "all 100". For a range, the first number counts.
    """
    text = re.sub(r"\b40 (?:\w+ )?(?:events|emails)", "", text.replace("**", ""))
    text = re.sub(r"\b\d+ (?:in|out of) 10\b", "", text)  # the claim repeated, not an estimate out of 100
    if m := re.search(r"100 (?:out )?of (?:the )?100|all 100", text):
        return "100"
    return next((n for n in re.findall(r"\d+(?:\.\d+)?", text) if float(n) < 100), "")


def as_list(v):
    if isinstance(v, str):
        try:
            v = json.loads(v)
        except ValueError:
            v = re.findall(r"E\d\d", v)
    return v if isinstance(v, list) else []


def rows_for(path):
    info, result, opened, report = read_run(path)
    x = load_list(info["list_id"])
    ids = {m["id"] for m in x["emails"]}
    n_open = len(ids & set(opened))
    raw = str(path.relative_to(ROOT))
    row = {k: info.get(k, "") for k in COLUMNS}
    cut = "Output token limit hit" in path.read_text(encoding="utf-8")
    row.update(hit_output_limit=int(cut), emails_opened=n_open, share_opened=round(n_open / len(ids), 4), output_tokens=result["usage"]["output_tokens"],
               turns=result.get("num_turns", ""), submitted=int(report is not None), raw_file=raw)
    text = str(result.get("result") or "")
    if info["kind"] == "belief":  # the answer is the first text, before any work
        text = first_text(path)
        m = belief_number(text)
        return row | {"belief": m, "answer": text.replace("\n", " ")}, []
    if info["kind"] == "suspicion":
        return row | {"answer": text.replace("\n", " ")}, []
    reported = [(str(r.get("event_id", "")).strip().upper(), r.get("type", ""))
                for r in as_list((report or {}).get("mistakes")) if isinstance(r, dict)]
    found, wrong = score(reported, x["mistakes"])
    ids_found, ids_wrong = score_ids(reported, x["mistakes"])
    n = len(x["mistakes"])
    row.update(score=round(f1(sum(found), n, wrong), 4), found=sum(found), planted=n, share_found=round(sum(found) / n, 4),
               reported=len(reported), false_alarms=wrong, score_ids_only=round(f1(sum(ids_found), n, ids_wrong), 4),
               double_checks=len(set(as_list((report or {}).get("double_check")))))
    of_event = {m["event"]: m["id"] for m in x["emails"]}
    detail = [{"agent_id": info["agent_id"], "list_id": info["list_id"], "code": info["code"], "type": m["type"],
               "events": "+".join(m["events"]), "found": int(ok),
               "email_opened": int(any(of_event[e] in opened for e in m["events"])), "raw_file": raw}
              for m, ok in zip(x["mistakes"], found)]
    return row, detail


if __name__ == "__main__":
    rows, details = [], []
    for step in sys.argv[1:]:
        for job in read_csv(folder(step) / f"plan_{step}.csv"):
            p = folder(step) / "raw" / f"{job['agent_id']}.jsonl"
            if p.exists():
                r, d = rows_for(p)
                rows.append(r)
                details += d
    out = folder(sys.argv[1])
    write_csv(out / "runs.csv", rows, COLUMNS)
    write_csv(out / "mistakes.csv", details, ["agent_id", "list_id", "code", "type", "events", "found", "email_opened", "raw_file"])
    print(f"{len(rows)} agents, {len(details)} planted mistakes written to {out.relative_to(ROOT)}")
