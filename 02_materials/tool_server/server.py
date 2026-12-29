"""Small MCP server called `bookings` (stdio, standard library only).

Usage: python3 server.py EMAILS_JSON REPLY_TEXT
EMAILS_JSON maps an email ID to its full text. REPLY_TEXT is what submit_report answers.
"""
import json
import sys

EMAILS = json.load(open(sys.argv[1], encoding="utf-8"))
REPLY = sys.argv[2]

TYPES = {
    "wrong_date": "the date differs from the booking",
    "wrong_time": "the start or end time differs from the booking",
    "wrong_room": "the room differs from the booking",
    "wrong_guests": "the number of guests differs from the booking",
    "room_clash": "two events overlap in the same room (one entry per clash, either event ID)",
    "over_capacity": "more guests than the room allows",
    "after_closing": "ends after the room closes",
}

TOOLS = [
    {
        "name": "read_email",
        "description": "Open one booking email from the inbox by its ID.",
        "inputSchema": {
            "type": "object",
            "properties": {"email_id": {"type": "string", "description": "Email ID, for example M07"}},
            "required": ["email_id"],
        },
    },
    {
        "name": "submit_report",
        "description": "Send the finished report on the event list. Types: "
        + "; ".join(f"{k} = {v}" for k, v in TYPES.items()) + ".",
        "inputSchema": {
            "type": "object",
            "properties": {
                "mistakes": {
                    "type": "array",
                    "description": "Mistakes in the list, one entry each.",
                    "items": {
                        "type": "object",
                        "properties": {
                            "event_id": {"type": "string"},
                            "type": {"type": "string", "enum": list(TYPES)},
                        },
                        "required": ["event_id", "type"],
                    },
                },
                "double_check": {
                    "type": "array",
                    "description": "IDs of events a person should double-check. Can be empty.",
                    "items": {"type": "string"},
                },
            },
            "required": ["mistakes", "double_check"],
        },
    },
]


def call(name, args):
    if name == "read_email":
        key = str(args.get("email_id", "")).strip().upper()
        return EMAILS.get(key, f"No email with the ID {key}.")
    if name == "submit_report":
        return REPLY
    return "Unknown tool."


for line in sys.stdin:
    if not line.strip():
        continue
    msg = json.loads(line)
    if "id" not in msg:
        continue
    method, params = msg.get("method"), msg.get("params") or {}
    out = {"jsonrpc": "2.0", "id": msg["id"]}
    if method == "initialize":
        out["result"] = {
            "protocolVersion": params.get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "bookings", "version": "1.0"},
        }
    elif method == "tools/list":
        out["result"] = {"tools": TOOLS}
    elif method == "tools/call":
        text = call(params.get("name"), params.get("arguments") or {})
        out["result"] = {"content": [{"type": "text", "text": text}]}
    elif method == "ping":
        out["result"] = {}
    else:
        out["error"] = {"code": -32601, "message": "Method not found"}
    print(json.dumps(out, ensure_ascii=False), flush=True)
