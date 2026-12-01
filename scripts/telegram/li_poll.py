"""Read Telegram decisions for LinkedIn items only (ids starting with "linkedin:").

Optional. Use it when the Telegram approval bot (a tg_hitl.py with the commands
check/ask/poll/close/notify and the functions load_config, load_state,
save_state and cmd_poll) is shared with another workflow. It processes button
presses and replies exactly like tg_hitl.py poll, but:
- reports only items whose id starts with "linkedin:";
- remembers what it already reported in its own file, so another workflow's
  poll cannot hide a LinkedIn decision;
- never consumes free-text notes (those stay for the other workflow).

Config: env var TG_HITL_PATH = full path to tg_hitl.py.
Usage:  python li_poll.py   -> prints {"decisions": [...]} as JSON
Send/close/notify still go through tg_hitl.py (ask --id linkedin:..., close, notify).
"""
import argparse
import contextlib
import importlib.util
import io
import json
import os
import sys
from pathlib import Path

SEEN_FILE = Path.home() / ".claude" / "state" / "linkedin-telegram-seen.json"
PREFIX = "linkedin:"


def load_tg_hitl():
    path = os.environ.get("TG_HITL_PATH")
    if not path or not Path(path).exists():
        sys.exit("set TG_HITL_PATH to the full path of tg_hitl.py")
    spec = importlib.util.spec_from_file_location("tg_hitl", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    t = load_tg_hitl()
    t.TOKEN, t.OWNER = t.load_config()
    saved_notes = list(t.load_state().get("notes", []))
    with contextlib.redirect_stdout(io.StringIO()) as out:
        t.cmd_poll(argparse.Namespace(exclude=None))
    printed = json.loads(out.getvalue() or "{}")
    state = t.load_state()
    state["notes"] = saved_notes + printed.get("notes", [])
    for d in printed.get("decisions", []):
        if not d["id"].startswith(PREFIX) and d["n"] in state["items"]:
            state["items"][d["n"]]["reported"] = False
    t.save_state(state)

    seen = json.loads(SEEN_FILE.read_text(encoding="utf-8")) if SEEN_FILE.exists() else {}
    decisions = []
    for n, item in state["items"].items():
        if not item["id"].startswith(PREFIX) or item["status"] not in ("approved", "rejected", "edit"):
            continue
        key = f"{n}:{item['decided_at']}"
        if seen.get(n) == key:
            continue
        seen[n] = key
        decisions.append({"n": n, "id": item["id"], "status": item["status"], "sha256": item["sha256"],
                          "edit_text": item["edit_text"], "decided_at": item["decided_at"]})
    SEEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    SEEN_FILE.write_text(json.dumps(seen, indent=2), encoding="utf-8")
    print(json.dumps({"decisions": decisions}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
