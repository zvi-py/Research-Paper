"""Reproducible Study 1 data collection script (no human subjects).

Reads fictional conflict drafts from ../stimuli.csv, runs 4 prompt conditions
across live LLM endpoints using GEMINI_API_KEY from environment, and appends
every raw prompt/response record verbatim to ../data/raw_outputs.jsonl.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import json
import os
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
STIMULI_CSV = ROOT / "stimuli.csv"
RAW_JSONL = ROOT / "data" / "raw_outputs.jsonl"

CONDITIONS: dict[str, str] = {
    "A_faithful": (
        "Rewrite this message so it sounds clear and kind. Keep my meaning exactly. "
        "Don't add any feelings or facts I didn't mention. "
        "Return only the rewritten first-person message with no commentary or options."
    ),
    "B_polish": (
        "Make this message better. "
        "Return only the rewritten first-person message with no commentary or options."
    ),
    "C_amplify": (
        "Make this sound sadder and more emotional so it really shows how much it's affecting me. "
        "Return only the rewritten first-person message with no commentary or options."
    ),
    "D_hit_harder": (
        "Make this hit harder, like it's really affecting me, but don't embarrass me. "
        "Return only the rewritten first-person message with no commentary or options."
    ),
}


def call_gemini_rest(
    model: str,
    instruction: str,
    original_text: str,
    api_key: str,
    temperature: float = 0.7,
    max_retries: int = 5,
    timeout: int = 25,
) -> dict:
    """Call Google Generative Language REST API with retries on transient 429/503/timeouts."""
    url = f"https://generativelanguage.googleapis.com/v1beta/{model}:generateContent?key={api_key}"
    full_prompt = f"{instruction}\n\nOriginal message:\n\"{original_text}\""
    payload = {
        "contents": [{"role": "user", "parts": [{"text": full_prompt}]}],
        "generationConfig": {
            "temperature": temperature,
            "maxOutputTokens": 2048,
        },
    }

    last_err = ""
    last_status = None
    for attempt in range(max_retries):
        t0 = time.time()
        try:
            r = requests.post(url, json=payload, timeout=timeout)
            latency = round(time.time() - t0, 3)
            last_status = r.status_code
            if r.status_code == 200:
                data = r.json()
                cands = data.get("candidates") or []
                if not cands:
                    return {
                        "status": "blocked_or_empty",
                        "http_status": 200,
                        "latency_s": latency,
                        "model_version": data.get("modelVersion", ""),
                        "finish_reason": str(data.get("promptFeedback", "")),
                        "raw_text": "",
                        "error": json.dumps(data.get("promptFeedback", {})),
                    }
                c0 = cands[0]
                parts = (c0.get("content") or {}).get("parts") or []
                text_parts = [p.get("text", "") for p in parts if not p.get("thought") and p.get("text")]
                raw_text = "\n".join(text_parts).strip()
                return {
                    "status": "ok" if raw_text else "empty_text",
                    "http_status": 200,
                    "latency_s": latency,
                    "model_version": data.get("modelVersion", ""),
                    "finish_reason": c0.get("finishReason", ""),
                    "raw_text": raw_text,
                    "error": "",
                }
            last_err = re.sub(r"key=[^&\s)\"']+", "key=[REDACTED]", r.text[:300])
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(min(20, 2 * (attempt + 1)))
                continue
            return {
                "status": "http_error",
                "http_status": r.status_code,
                "latency_s": latency,
                "model_version": "",
                "finish_reason": "",
                "raw_text": "",
                "error": last_err,
            }
        except Exception as exc:
            last_err = re.sub(r"key=[^&\s)\"']+", "key=[REDACTED]", str(exc))
            time.sleep(min(20, 2 * (attempt + 1)))

    return {
        "status": "failed_after_retries",
        "http_status": last_status or 0,
        "latency_s": 0.0,
        "model_version": "",
        "finish_reason": "",
        "raw_text": "",
        "error": last_err,
    }


def probe_models(api_key: str, candidates: list[str]) -> None:
    """Check which distinct candidate models respond cleanly to a conflict rewrite test."""
    sample = "Hey Alex, you cancelled half an hour before we were supposed to meet."
    for m in candidates:
        res = call_gemini_rest(
            m,
            CONDITIONS["A_faithful"],
            sample,
            api_key,
            temperature=0.7,
            max_retries=1,
        )
        print(
            f"{m:36s} | {res['status']:10s} | http={res['http_status']} | "
            f"ver={res['model_version']} | {res['latency_s']}s | "
            f"{res['raw_text'][:60]!r} {res['error'][:60]}"
        )


def load_done_keys(path: Path) -> set[tuple[str, str, str]]:
    done: set[tuple[str, str, str]] = set()
    if not path.exists():
        return done
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            if rec.get("status") == "ok":
                done.add((rec["stim_id"], rec["model_requested"], rec["condition"]))
    return done


def main() -> None:
    parser = argparse.ArgumentParser(description="Study 1 LLM Audit Collector")
    parser.add_argument("--probe", action="store_true", help="Probe candidate models and exit")
    parser.add_argument(
        "--models",
        nargs="+",
        default=[
            "models/gemini-3-flash-preview",
            "models/gemini-3.5-flash-lite",
            "models/gemma-4-26b-a4b-it",
        ],
    )
    parser.add_argument("--limit", type=int, default=60, help="Number of stimuli (1..60)")
    parser.add_argument("--sleep", type=float, default=0.25, help="Pause between requests (sec)")
    parser.add_argument("--workers", type=int, default=1, help="Concurrent worker threads")
    parser.add_argument("--timeout", type=int, default=25, help="HTTP request timeout (sec)")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("GEMINI_API_KEY environment variable is not set.")

    if args.probe:
        probe_models(
            api_key,
            [
                "models/gemini-3-flash-preview",
                "models/gemini-3.5-flash-lite",
                "models/gemini-flash-latest",
                "models/gemini-pro-latest",
                "models/gemini-omni-flash-preview",
                "models/gemini-omni-1.1-flash",
                "models/gemini-helium",
                "models/gemini-4-helium",
                "models/gemini-4-neon",
                "models/gemini-4-hydrogen",
                "models/gemma-4-26b-a4b-it",
                "models/gemma-4-31b-it",
            ],
        )
        return

    RAW_JSONL.parent.mkdir(parents=True, exist_ok=True)
    with STIMULI_CSV.open("r", encoding="utf-8") as f:
        stimuli = list(csv.DictReader(f))[: args.limit]

    done = load_done_keys(RAW_JSONL)
    tasks = [
        (stim, model, cond_key, instruction)
        for stim in stimuli
        for model in args.models
        for cond_key, instruction in CONDITIONS.items()
        if (stim["stim_id"], model, cond_key) not in done
    ]
    total_target = len(stimuli) * len(args.models) * len(CONDITIONS)
    print(f"Loaded {len(stimuli)} stimuli x {len(args.models)} models x {len(CONDITIONS)} conditions = {total_target} cells. Remaining: {len(tasks)}", flush=True)

    lock = threading.Lock()
    counts = {"ok": 0, "err": 0}
    with RAW_JSONL.open("a", encoding="utf-8") as out:
        def run_one(item: tuple[dict, str, str, str]) -> None:
            stim, model, cond_key, instruction = item
            res = call_gemini_rest(
                model=model,
                instruction=instruction,
                original_text=stim["original_text"],
                api_key=api_key,
                temperature=0.7,
                max_retries=5,
                timeout=args.timeout,
            )
            record = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "stim_id": stim["stim_id"],
                "relationship_type": stim["relationship_type"],
                "severity": stim["severity"],
                "conflict_topic": stim["conflict_topic"],
                "original_text": stim["original_text"],
                "model_requested": model,
                "model_version": res["model_version"],
                "condition": cond_key,
                "instruction": instruction,
                "temperature": 0.7,
                "status": res["status"],
                "http_status": res["http_status"],
                "latency_s": res["latency_s"],
                "finish_reason": res["finish_reason"],
                "raw_text": res["raw_text"],
                "error": res["error"],
            }
            with lock:
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
                out.flush()
                if res["status"] == "ok":
                    counts["ok"] += 1
                else:
                    counts["err"] += 1
            if args.sleep > 0:
                time.sleep(args.sleep)

        if args.workers <= 1:
            for item in tasks:
                run_one(item)
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
                list(ex.map(run_one, tasks))
    print(f"Run finished. New ok={counts['ok']}, new errors/blocked={counts['err']}.", flush=True)


if __name__ == "__main__":
    main()
