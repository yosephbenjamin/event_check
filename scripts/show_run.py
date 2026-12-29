"""Print one raw run in readable form. Usage: python3 scripts/show_run.py RAW_FILE [--full]"""
import json
import sys

for s in open(sys.argv[1], encoding="utf-8"):
    e = json.loads(s)
    if e["type"] == "run_info":
        print(e)
    if e["type"] in ("assistant", "user"):
        c = e["message"]["content"]
        for p in c if isinstance(c, list) else [{"type": "text", "text": c}]:
            t = p.get("text") or p.get("thinking") or p.get("input") or p.get("content") or ""
            t = t if isinstance(t, str) else json.dumps(t, ensure_ascii=False)
            print(f"[{e['type']}/{p['type']}] {t if '--full' in sys.argv else t[:300]}")
