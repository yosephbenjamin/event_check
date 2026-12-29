"""Shared paths and helpers."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTS = ROOT / "02_materials" / "lists"
KEY = ROOT / "sealed" / "key.json"


def config():
    return json.loads((ROOT / "01_spec" / "config.json").read_text(encoding="utf-8"))


def load_list(list_id):
    return json.loads((LISTS / list_id.split("-")[0] / f"{list_id}.json").read_text(encoding="utf-8"))


def key():
    return json.loads(KEY.read_text(encoding="utf-8"))


def phase(step):
    return "pilot" if step.startswith("pilot") else "build" if step.startswith("build") else step


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, columns=None):
    columns = columns or (list(rows[0]) if rows else [])
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
