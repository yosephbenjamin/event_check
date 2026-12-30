"""Freeze the plan: save the hashes of everything that decides the result, and the time.

Usage: python3 scripts/freeze.py    (refuses to run twice)
"""
import hashlib
import json
import sys
from datetime import datetime, timezone

from common import ROOT

FILES = ["01_spec/hypothesis.md", "01_spec/config.json", "sealed/key.json", "02_materials/tool_server/server.py",
         "04_runs/plan_main.csv"] + [f"scripts/{n}.py" for n in (
             "common", "make_lists", "emails", "check_lists", "prompts", "make_plan", "run_agents", "score", "stats", "analyse")]

if __name__ == "__main__":
    out = ROOT / "01_spec" / "freeze.json"
    if out.exists():
        sys.exit("already frozen")
    files = FILES + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "02_materials" / "lists" / "main").glob("*.json"))
    out.write_text(json.dumps({"frozen_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                               "sha256": {f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in files}}, indent=1) + "\n")
    print(f"{len(files)} files frozen")
