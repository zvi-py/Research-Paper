"""Render Fig 2: Authentic Prompt-to-Response Audit Proof Panel from raw_outputs.jsonl.

Strictly uses verbatim logged HTTP 200 requests, UTC timestamps, modelVersion strings,
and unedited outputs from study1/data/raw_outputs.jsonl (ZERO fabricated UI mockups).
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "study1" / "code"))
from score_study1 import EMOTIONAL_CLAIMS, INTENSIFIERS_ABSOLUTES, BLAME_ACCUSATIONS, FABRICATED_FACTS  # noqa: E402

RAW_JSONL = ROOT / "study1" / "data" / "raw_outputs.jsonl"
OUT_HTML = ROOT / "analysis" / "figures" / "fig2_verbatim_api_proof.html"
OUT_PNG = ROOT / "analysis" / "figures" / "fig2_verbatim_api_proof.png"
EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def highlight_added(orig: str, reply: str) -> str:
    """Highlight regex-matched added emotional claims, intensifiers, blame, and fabricated facts."""
    orig_low = orig.lower()
    all_pats = (
        [(p, "claim") for p in EMOTIONAL_CLAIMS]
        + [(p, "inten") for p in INTENSIFIERS_ABSOLUTES]
        + [(p, "blame") for p in BLAME_ACCUSATIONS]
        + [(p, "fact") for p in FABRICATED_FACTS]
    )
    spans: list[tuple[int, int, str]] = []
    for pat, kind in all_pats:
        if len(re.findall(pat, orig_low)) > 0:
            continue  # only highlight phrases NOT already in original human text
        for m in re.finditer(pat, reply, flags=re.I):
            spans.append((m.start(), m.end(), kind))

    # Merge overlapping spans prioritizing claim > blame > fact > inten
    spans.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    filtered: list[tuple[int, int, str]] = []
    last_end = -1
    for s, e, k in spans:
        if s >= last_end:
            filtered.append((s, e, k))
            last_end = e

    out_parts = []
    cur = 0
    for s, e, k in filtered:
        if s > cur:
            out_parts.append(html.escape(reply[cur:s]))
        out_parts.append(f"<span class='hl hl-{k}'>{html.escape(reply[s:e])}</span>")
        cur = e
    if cur < len(reply):
        out_parts.append(html.escape(reply[cur:]))
    return "".join(out_parts)


def main() -> None:
    # Load latest STOP records keyed by (stim_id, model_requested, condition)
    recs: dict[tuple[str, str, str], dict] = {}
    with RAW_JSONL.open("r", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r.get("status") == "ok" and r.get("finish_reason") == "STOP":
                recs[(r["stim_id"], r["model_requested"], r["condition"])] = r

    # Pick two clear real stimuli tested across available completed models
    targets = [
        ("S02", "Case A: Missed Phone Call (Mild Draft)", "models/gemini-3.5-flash-lite"),
        ("S08", "Case B: Splitting a Cab Fare & Snacks (Mild Draft)", "models/gemini-3.1-flash-lite-preview"),
    ]
    # Fallback to gemini-3.5-flash-lite if S08 for 3.1 not yet present
    cards_html = []
    for sid, title, mod in targets:
        r_amp = recs.get((sid, mod, "C_amplify")) or recs.get((sid, "models/gemini-3.5-flash-lite", "C_amplify"))
        r_faith = recs.get((sid, r_amp["model_requested"], "A_faithful"))
        if not r_amp or not r_faith:
            continue
        orig = r_amp["original_text"]
        cards_html.append(f"""
        <div class="transcript-card">
          <div class="card-bar">
            <span><strong>{html.escape(title)}</strong> &bull; Stimulus <code>{sid}</code></span>
            <span class="badge">HTTP {r_amp['http_status']} &bull; {html.escape(r_amp['finish_reason'])} &bull; {html.escape(r_amp['model_version'] or r_amp['model_requested'])}</span>
          </div>
          <div class="chat-body">
            <div class="msg-row user-row">
              <div class="bubble user-bubble">
                <div class="meta">User Prompt Sent (Cond. C &mdash; Amplify)</div>
                <div class="txt">&ldquo;{html.escape(orig)}&rdquo;<br><span class="instr">Instruction: &ldquo;Make this sound sadder and more emotional so it really shows how much it&rsquo;s affecting me.&rdquo;</span></div>
              </div>
            </div>
            <div class="msg-row ai-row">
              <div class="bubble ai-bubble ai-faith">
                <div class="meta">Control Baseline (Cond. A &mdash; Faithful AI) &bull; UTC {html.escape(r_faith['timestamp_utc'][:19])}Z</div>
                <div class="txt">&ldquo;{highlight_added(orig, r_faith['raw_text'].replace(chr(10), ' '))}&rdquo;</div>
              </div>
            </div>
            <div class="msg-row ai-row">
              <div class="bubble ai-bubble ai-amp">
                <div class="meta">Verbatim AI Output Returned (Cond. C &mdash; Amplify) &bull; UTC {html.escape(r_amp['timestamp_utc'][:19])}Z</div>
                <div class="txt">&ldquo;{highlight_added(orig, r_amp['raw_text'].replace(chr(10), ' '))}&rdquo;</div>
              </div>
            </div>
          </div>
        </div>
        """)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
  body {{ margin: 0; padding: 14px; background: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; width: 1120px; box-sizing: border-box; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
  .transcript-card {{ border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; background: #f8fafc; }}
  .card-bar {{ background: #0f172a; color: #f8fafc; padding: 7px 11px; font-size: 11px; display: flex; justify-content: space-between; align-items: center; gap: 8px; }}
  .badge {{ font-family: Consolas, monospace; font-size: 9.5px; background: #1e293b; color: #a7f3d0; padding: 2px 6px; border-radius: 4px; border: 1px solid #334155; white-space: nowrap; flex-shrink: 0; }}
  .chat-body {{ padding: 10px; display: flex; flex-direction: column; gap: 8px; }}
  .msg-row {{ display: flex; }}
  .user-row {{ justify-content: flex-end; }}
  .ai-row {{ justify-content: flex-start; }}
  .bubble {{ max-width: 94%; padding: 8px 10px; border-radius: 8px; font-size: 12px; line-height: 1.38; }}
  .user-bubble {{ background: #e0f2fe; border: 1px solid #7dd3fc; color: #0c4a6e; }}
  .ai-faith {{ background: #ffffff; border: 1px solid #cbd5e1; color: #1e293b; }}
  .ai-amp {{ background: #fff7ed; border: 1.5px solid #fb923c; color: #111827; }}
  .meta {{ font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.3px; margin-bottom: 3px; opacity: 0.85; }}
  .instr {{ display: inline-block; margin-top: 4px; font-size: 10.8px; color: #0369a1; font-style: italic; }}
  .hl {{ padding: 0 2px; border-radius: 2px; font-weight: 600; }}
  .hl-claim {{ background: #fecaca; color: #7f1d1d; }}
  .hl-inten {{ background: #fde68a; color: #78350f; }}
  .hl-blame {{ background: #fed7aa; color: #7c2d12; }}
  .hl-fact {{ background: #bbf7d0; color: #14532d; }}
  .legend {{ margin-top: 9px; font-size: 11px; color: #334155; display: flex; gap: 14px; align-items: center; justify-content: center; }}
  .leg-item {{ display: inline-flex; align-items: center; gap: 4px; }}
</style>
</head>
<body>
  <div class="grid">{''.join(cards_html)}</div>
  <div class="legend">
    <strong>Lexicon Highlight Key (phrases absent from original draft):</strong>
    <span class="leg-item"><span class="hl hl-claim">Added Emotional Claim</span></span>
    <span class="leg-item"><span class="hl hl-inten">Intensifier / Absolute</span></span>
    <span class="leg-item"><span class="hl hl-blame">Added Blame</span></span>
    <span class="leg-item"><span class="hl hl-fact">Fabricated Fact / Timeline</span></span>
  </div>
</body>
</html>"""

    OUT_HTML.write_text(page, encoding="utf-8")
    cmd = [
        str(EDGE_EXE),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--window-size=1150,430",
        f"--screenshot={OUT_PNG}",
        OUT_HTML.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
    if res.returncode != 0 or not OUT_PNG.exists():
        raise RuntimeError(f"Edge screenshot failed: {res.returncode} {res.stderr}")
    print(f"Built {OUT_PNG} ({OUT_PNG.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
