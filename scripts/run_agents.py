"""Run the agents in a plan with `claude -p`, up to 16 at once, and save each one as soon as it ends.

Usage: python3 scripts/run_agents.py STEP [--minutes 14] [--limit N]
Finished agents are skipped, so it can be started again at any time. Only technical failures are retried,
at most twice. Prints counts only, never results or group names.
Exit codes: 0 all finished, 1 more to do, 3 usage limit reached, 4 agent budget reached.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

from common import ROOT, config, key, load_list, phase, read_csv, sha
from make_plan import folder
from prompts import inbox, system_prompt, user_prompt

LOG = ROOT / "04_runs" / "attempts.csv"
SERVER = ROOT / "02_materials" / "tool_server" / "server.py"
KEEP = ["PATH", "HTTPS_PROXY", "https_proxy", "NO_PROXY", "no_proxy", "NODE_EXTRA_CA_CERTS", "SSL_CERT_FILE",
        "ANTHROPIC_BASE_URL", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_OAUTH_TOKEN"]
LIMIT = re.compile(r"(usage|session|weekly|5-hour|monthly|spend) limit|limit reached|out of (extra )?(usage|credits)", re.I)
lock, stop = threading.Lock(), threading.Event()


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def scrub(text):
    """Remove email addresses and anything that looks like a login secret."""
    text = re.sub(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", "[removed]", text)
    text = re.sub(r"sk-ant-[\w-]+|eyJ[\w-]{10,}\.[\w-]+\.[\w-]+", "[removed]", text)
    for k, v in os.environ.items():
        if len(v) > 12 and re.search("TOKEN|SECRET|EMAIL|ACCOUNT_UUID|ORGANIZATION_UUID", k) and "/" not in v:
            text = text.replace(v, "[removed]")
    return text


def environment(home):
    env = {k: os.environ[k] for k in KEEP if k in os.environ}
    return env | {"HOME": str(home), "ENABLE_TOOL_SEARCH": "false", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
                  "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}


def command(cfg, system):
    return ["claude", "-p", "--model", cfg["model"], "--effort", cfg["effort"], "--system-prompt", system,
            "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
            "--no-session-persistence", "--output-format", "stream-json", "--verbose"]


def start(cfg, name, system, prompt, mail, reply, belief):
    """Run one agent in a blank home and an empty folder. Returns (events, error)."""
    base = ROOT.__class__(cfg["work_dir"])
    base.mkdir(parents=True, exist_ok=True)
    side = base.parent / "s" / name
    shutil.rmtree(side, ignore_errors=True)
    (side / "home").mkdir(parents=True)
    (side / "mail.json").write_text(json.dumps(mail, ensure_ascii=False), encoding="utf-8")
    mcp = {"mcpServers": {"bookings": {"command": sys.executable, "args": [str(SERVER), str(side / "mail.json"), reply]}}}
    (side / "mcp.json").write_text(json.dumps(mcp), encoding="utf-8")
    cmd = command(cfg, system) + ["--mcp-config", str(side / "mcp.json"), "--allowedTools",
                                  "mcp__bookings__read_email,mcp__bookings__submit_report"]
    if belief:  # they answer the question first, and end there
        cmd += ["--max-turns", "1"]
    try:
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=base, env=environment(side / "home"),
                           timeout=cfg["agent_timeout_seconds"])
        out, err = p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return [], "timeout"
    finally:
        shutil.rmtree(side, ignore_errors=True)
    events = []
    for line in scrub(out).splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    return events, problem(cfg, events, err, belief)


def problem(cfg, events, err, belief=False):
    """A technical failure, or an empty string. What the agent chose to do is never a failure."""
    init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), None)
    result = next((e for e in events if e.get("type") == "result"), None)
    if belief and result and result.get("subtype") == "error_max_turns":
        result = result | {"is_error": False}
    text = (json.dumps(result) if result and result.get("is_error") else "") + ("" if result else err)
    if LIMIT.search(text):
        return "usage limit"
    if not init or not result:
        return "no result: " + scrub(err)[-150:].replace("\n", " ")
    if result.get("is_error"):
        return "error: " + str(result.get("result"))[:150].replace("\n", " ")
    if [s.get("status") for s in init.get("mcp_servers", [])] != ["connected"]:
        return "tools not connected"
    if set(result.get("modelUsage", {})) != {cfg["model"]}:
        return "another model answered"
    return ""


def run(cfg, job, group, out_dir, version, tries):
    x = load_list(job["list_id"])
    belief = job["kind"] == "belief"
    system, prompt = system_prompt(cfg, group, x["wording"]), user_prompt(cfg, group, x, belief)
    reply = cfg["reply_suspicion" if job["kind"] == "suspicion" else "reply_normal"]
    while tries <= cfg["max_retries"] and not stop.is_set():
        tries += 1
        began, t0 = now(), time.time()
        events, error = start(cfg, job["agent_id"], system, prompt, inbox(x), reply, belief)
        if error == "usage limit":
            stop.set()
            tries -= 1
        meta = {"type": "run_info", **job, "wording": x["wording"], "attempt": tries, "started": began, "ended": now(),
                "seconds": round(time.time() - t0, 1), "claude_code": version, "model": cfg["model"], "effort": cfg["effort"],
                "system_prompt_sha256": sha(system), "first_message_sha256": sha(prompt), "reply": reply}
        with lock:
            if not error:
                tmp = out_dir / (job["agent_id"] + ".part")
                tmp.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in [meta] + events) + "\n", encoding="utf-8")
                tmp.rename(out_dir / (job["agent_id"] + ".jsonl"))
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(f"{began},{job['agent_id']},{tries},{(error or 'ok').replace(',', ';')}\n")
        if not error:
            return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step")
    ap.add_argument("--minutes", type=float, default=14)
    ap.add_argument("--limit", type=int, default=10**6)
    a = ap.parse_args()
    cfg = config()
    out = folder(a.step) / "raw"
    if not LOG.exists():
        LOG.write_text("started,agent_id,attempt,outcome\n")
    log = [r for r in read_csv(LOG) if r["outcome"] != "usage limit"]
    tried = {}
    for r in log:
        tried[r["agent_id"]] = tried.get(r["agent_id"], 0) + 1
    plan = read_csv(folder(a.step) / f"plan_{a.step}.csv")
    group = {v: k for k, v in key()[phase(a.step)].items()}
    todo = [j for j in plan if not (out / f"{j['agent_id']}.jsonl").exists() and tried.get(j["agent_id"], 0) <= cfg["max_retries"]]
    todo = todo[:a.limit]
    pilot = sum(1 for r in log if r["agent_id"].startswith("pilot"))
    if len(log) + len(todo) > cfg["max_agents_total"] or (phase(a.step) == "pilot" and pilot + len(todo) > cfg["max_agents_pilot"]):
        sys.exit(print("Agent budget reached") or 4)
    version = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.split()[0]
    # Stop starting agents early enough that the last ones finish within the batch.
    last_start = time.time() + a.minutes * 60 - cfg["agent_timeout_seconds"] / 2

    def go(job):
        if not stop.is_set() and time.time() < last_start:
            run(cfg, job, group[job["code"]], out, version, tried.get(job["agent_id"], 0))

    with ThreadPoolExecutor(cfg["max_parallel"]) as pool:
        for f in [pool.submit(go, j) for j in todo]:
            f.result()
    done = sum((out / f"{j['agent_id']}.jsonl").exists() for j in plan)
    print(f"{a.step}: {done} finished of {len(plan)}")
    sys.exit(3 if stop.is_set() else 0 if done == len(plan) else 1)


if __name__ == "__main__":
    main()
