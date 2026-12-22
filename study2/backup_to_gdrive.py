"""Back up verified research data, LaTeX manuscript, and PDF to Google Drive (zaveriya.edu@gmail.com).

Usage:
    python study2/backup_to_gdrive.py

Uploads/updates core verified files in Drive folder:
    https://drive.google.com/drive/folders/1oRxmIa_zDLNWZqH-4RF3I04taYp-LOhC
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRIVE_FOLDER_ID = "1oRxmIa_zDLNWZqH-4RF3I04taYp-LOhC"

FILES_TO_BACKUP = [
    ROOT / "paper" / "draft_paper.pdf",
    ROOT / "paper" / "draft.tex",
    ROOT / "paper" / "references.bib",
    ROOT / "lit" / "lit_matrix.csv",
    ROOT / "study1" / "data" / "raw_outputs.jsonl",
    ROOT / "study1" / "data" / "scored_outputs.csv",
    ROOT / "study1" / "data" / "nameless_examples_raw.json",
    ROOT / "analysis" / "study1_stats_report.md",
    ROOT / "analysis" / "peer_validation_summary.json",
    ROOT / "study1" / "data" / "peer_validation.csv",
    ROOT / "logs" / "private_participant_proofs.csv",
    ROOT / "study2" / "google_sheets_webhook.gs",
]


def existing_drive_files() -> dict[str, str]:
    res = subprocess.run(
        ["gdrive", "readonly", "ls", DRIVE_FOLDER_ID, "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    items = json.loads(res.stdout or "[]")
    if isinstance(items, dict):
        items = items.get("files", [])
    return {item["name"]: item["id"] for item in items if "name" in item and "id" in item}


def main() -> None:
    existing = existing_drive_files()
    for path in FILES_TO_BACKUP:
        if not path.exists():
            continue
        if path.name in existing:
            cmd = ["gdrive", "mutate", "update", existing[path.name], str(path)]
        else:
            cmd = ["gdrive", "mutate", "upload", str(path), "--parent", DRIVE_FOLDER_ID]
        out = subprocess.run(cmd, capture_output=True, text=True, check=False)
        print(path.name, "->", out.stdout.strip() or out.stderr.strip()[:140])
        time.sleep(2.0)


if __name__ == "__main__":
    main()
