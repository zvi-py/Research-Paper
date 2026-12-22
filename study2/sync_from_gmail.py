"""Parse & ingest verified participant votes/screenshots exported from `gmail readonly read --json`.

Usage (run piped from the authenticated Antigravity `gmail` CLI):
    gmail readonly read "Verified" --max 50 --json | python study2/sync_from_gmail.py
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPORT_DIR = ROOT / "study2" / "inbox_exports"
OUT_JSON = EXPORT_DIR / "gmail_synced_proofs.json"


def extract_json_records(text: str, msg_id: str, sender_header: str) -> list[dict]:
    records: list[dict] = []
    for m in re.finditer(r"(?:Full JSON Proof|Audit Record|AI reply|screenshot \+ AI reply):\s*(\{[\s\S]*\})", text):
        candidate = m.group(1).strip()
        try:
            obj = json.loads(candidate)
        except json.JSONDecodeError:
            last_brace = candidate.rfind("}")
            if last_brace == -1:
                continue
            try:
                obj = json.loads(candidate[: last_brace + 1])
            except json.JSONDecodeError:
                continue

        if isinstance(obj, dict) and isinstance(obj.get("rounds"), list):
            for r in obj["rounds"]:
                if isinstance(r, dict):
                    r["_gmail_msg_id"] = msg_id
                    r["_gmail_from"] = sender_header
                    records.append(r)
        elif isinstance(obj, dict):
            obj["_gmail_msg_id"] = msg_id
            obj["_gmail_from"] = sender_header
            records.append(obj)
    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=Path, help="Optional JSON file from gmail readonly read --json")
    args = parser.parse_args()

    raw_out = args.file.read_text(encoding="utf-8") if args.file else sys.stdin.read()
    raw_out = raw_out.strip()
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    records: list[dict] = []
    if raw_out and raw_out not in {"[]", "null"}:
        payload = json.loads(raw_out)
        msgs = payload if isinstance(payload, list) else payload.get("messages", [])
        for msg in msgs:
            body = msg.get("body") or msg.get("text") or msg.get("snippet") or ""
            msg_id = str(msg.get("id") or "")
            sender_hdr = str(msg.get("from") or "")
            records.extend(extract_json_records(body, msg_id, sender_hdr))

    OUT_JSON.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Synced {len(records)} record(s) from Gmail -> {OUT_JSON}")

    subprocess.run([sys.executable, str(ROOT / "study2" / "ingest_peer_data.py")], check=True)
    if records:
        subprocess.run([sys.executable, str(ROOT / "paper" / "build_draft_pdf.py")], check=True)


if __name__ == "__main__":
    main()
