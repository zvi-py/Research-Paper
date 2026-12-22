"""Ingest real participant votes & cross-platform replies from Google Sheets / FormSubmit JSON.

Usage:
    python study2/ingest_peer_data.py

Place exported CSV files from Google Sheets (Verified_Submissions tab) or
downloaded JSON proof bundles into: study2/inbox_exports/

Outputs:
1. logs/private_participant_proofs.csv (GITIGNORED - holds full sender_name + sender_email proof)
2. study1/data/peer_validation.csv      (Anonymized SHA-256 participant IDs safe for public repo)
3. analysis/peer_validation_summary.json (Summary stats read directly by paper/build_draft_pdf.py)
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
EXPORT_DIR = ROOT / "study2" / "inbox_exports"
PRIVATE_OUT = ROOT / "logs" / "private_participant_proofs.csv"
ANON_OUT = ROOT / "study1" / "data" / "peer_validation.csv"
SUMMARY_OUT = ROOT / "analysis" / "peer_validation_summary.json"

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def anon_pid(email: str) -> str:
    digest = hashlib.sha256(email.strip().lower().encode("utf-8")).hexdigest()[:10]
    return f"P_{digest}"


def load_raw_records() -> list[dict]:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []

    for csv_path in sorted(EXPORT_DIR.glob("*.csv")):
        with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                row["_source_file"] = csv_path.name
                rows.append(row)

    for json_path in sorted(EXPORT_DIR.glob("*.json")):
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        items = payload if isinstance(payload, list) else (payload.get("rounds") if isinstance(payload, dict) and isinstance(payload.get("rounds"), list) else [payload])
        for item in items:
            if isinstance(item, dict):
                item["_source_file"] = json_path.name
                rows.append(item)

    return rows


def main() -> None:
    raw_rows = load_raw_records()
    valid: list[dict] = []
    seen_keys: set[tuple[str, str, str, str]] = set()

    for r in raw_rows:
        name = str(r.get("sender_name") or "").strip()
        email = str(r.get("sender_email") or "").strip().lower()
        consent = str(r.get("consent_verified") or "").strip().lower() in {"true", "1", "yes"}
        if len(name) < 2 or not EMAIL_RE.match(email) or not consent:
            continue

        ts = str(r.get("timestamp_utc") or r.get("client_timestamp_utc") or "").strip()
        ex_id = str(r.get("example_id") or "").strip()
        cond = str(r.get("condition") or "").strip()
        dedup_key = (email, ts, ex_id, cond)
        if dedup_key in seen_keys:
            continue
        seen_keys.add(dedup_key)

        try:
            stars = int(r.get("drama_stars_1_5") or 0)
        except ValueError:
            stars = 0

        valid.append({
            "participant_id": anon_pid(email),
            "sender_name": name,
            "sender_email": email,
            "consent_verified": True,
            "timestamp_utc": ts,
            "round_num": r.get("round_num", ""),
            "record_type": str(r.get("record_type") or "quick_vote"),
            "example_id": ex_id,
            "condition": cond,
            "drama_stars_1_5": stars if 1 <= stars <= 5 else None,
            "mcq_added_unfelt_emotion": str(r.get("mcq_added_unfelt_emotion") or "").strip(),
            "mcq_sender_feeling_if_sent": str(r.get("mcq_sender_feeling_if_sent") or "").strip(),
            "mcq_send_willingness": str(r.get("mcq_send_willingness") or "").strip(),
            "app_tested": str(r.get("app_tested") or "").strip(),
            "original_draft": str(r.get("original_draft") or "").strip(),
            "ai_reply_rated": str(r.get("ai_reply_rated") or r.get("verbatim_ai_reply") or "").strip(),
            "source_file": r.get("_source_file", ""),
        })

    SUMMARY_OUT.parent.mkdir(parents=True, exist_ok=True)
    if not valid:
        summary = {
            "status": "awaiting_real_peer_submissions",
            "total_verified_rounds": 0,
            "unique_verified_participants": 0,
            "note": "Place exported CSV/JSON responses into study2/inbox_exports/ and re-run this script.",
        }
        SUMMARY_OUT.write_text(json.dumps(summary, indent=2), encoding="utf-8")
        print("0 verified peer responses found in study2/inbox_exports/. Wrote empty status summary.")
        return

    df = pd.DataFrame(valid)
    PRIVATE_OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PRIVATE_OUT, index=False, encoding="utf-8")

    anon_cols = [c for c in df.columns if c not in {"sender_name", "sender_email"}]
    df[anon_cols].to_csv(ANON_OUT, index=False, encoding="utf-8")

    stars_series = df["drama_stars_1_5"].dropna()
    invent_counts = Counter(df["mcq_added_unfelt_emotion"].replace("", pd.NA).dropna())
    feel_counts = Counter(df["mcq_sender_feeling_if_sent"].replace("", pd.NA).dropna())
    send_counts = Counter(df["mcq_send_willingness"].replace("", pd.NA).dropna())

    summary = {
        "status": "verified_peer_data_loaded",
        "total_verified_rounds": int(len(df)),
        "unique_verified_participants": int(df["participant_id"].nunique()),
        "mean_drama_stars_1_5": round(float(stars_series.mean()), 3) if len(stars_series) else None,
        "sd_drama_stars_1_5": round(float(stars_series.std(ddof=1)), 3) if len(stars_series) > 1 else None,
        "invented_drama_counts": dict(invent_counts),
        "sender_feeling_counts": dict(feel_counts),
        "send_willingness_counts": dict(send_counts),
        "external_apps_tested": dict(Counter(df["app_tested"].replace("", pd.NA).dropna())),
    }
    SUMMARY_OUT.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(
        f"Ingested {summary['total_verified_rounds']} verified rounds from "
        f"{summary['unique_verified_participants']} unique participants -> {ANON_OUT} & {SUMMARY_OUT}"
    )


if __name__ == "__main__":
    main()
