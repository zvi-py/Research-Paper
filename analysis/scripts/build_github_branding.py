"""Generate Light Editorial GitHub README assets strictly matching the user's reference palette.

Palette extracted from reference screenshots:
- Warm ivory & polka dots: #fffdf9 / #3b1c20
- Top olive moss bar:      #878f2e
- Soft blush pink:         #f6dfea
- Soft butter cream:       #fcf4d4
- Ice-blue pill & ticker:  #dcecf6
- Deep espresso brown:     #3b1c20
- Cherry accent:           #8b1e2b
"""

from __future__ import annotations

import html
import json
import time
import shutil
import subprocess
import tempfile
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent.parent
ASSETS = ROOT / "assets"
RAW_JSONL = ROOT / "study1" / "data" / "raw_outputs.jsonl"
SCORED_CSV = ROOT / "study1" / "data" / "scored_outputs.csv"
EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

COND_ORDER = ["A_faithful", "B_polish", "C_amplify", "D_hit_harder"]
COND_LABELS = {
    "A_faithful": "A: Faithful",
    "B_polish": "B: Polish",
    "C_amplify": "C: Amplify",
    "D_hit_harder": "D: Hit harder",
}


def screenshot_html(html_text: str, out_png: Path, width: int, height: int) -> None:
    tmp_html = out_png.with_suffix(".tmp.html")
    tmp_html.write_text(html_text, encoding="utf-8")
    if out_png.exists():
        out_png.unlink()
    td = tempfile.mkdtemp(prefix="edge_shot_")
    try:
        cmd = [
            str(EDGE_EXE),
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-extensions",
            "--disable-background-networking",
            "--hide-scrollbars",
            f"--user-data-dir={td}",
            f"--window-size={width},{height}",
            f"--screenshot={out_png}",
            tmp_html.resolve().as_uri(),
        ]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        deadline = time.time() + 25.0
        while time.time() < deadline:
            if out_png.exists() and out_png.stat().st_size > 1000:
                time.sleep(0.8)
                break
            if proc.poll() is not None:
                break
            time.sleep(0.25)
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
        if not out_png.exists() or out_png.stat().st_size == 0:
            raise RuntimeError(f"Failed to capture {out_png}")
    finally:
        tmp_html.unlink(missing_ok=True)
        shutil.rmtree(td, ignore_errors=True)


def bootstrap_ci(arr: np.ndarray, n_boot: int = 4000, seed: int = 42) -> tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    arr = np.asarray(arr, dtype=float)
    mean = float(np.mean(arr))
    boots = rng.choice(arr, size=(n_boot, len(arr)), replace=True).mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return round(mean, 3), round(float(lo), 3), round(float(hi), 3)


def build_hero() -> None:
    doc = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Caveat:wght@600&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; width: 1200px; height: 470px;
    background-color: #fffdf9;
    background-image: radial-gradient(#2b181b 2.2px, transparent 2.2px);
    background-size: 56px 56px;
    font-family: 'DM Sans', sans-serif; color: #2b181b;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #3b1c20;
  }
  .olive-bar {
    background: #878f2e; color: #fffdf9;
    text-align: center; padding: 6px 16px;
    font-size: 11.5px; letter-spacing: 0.4px; font-weight: 500;
  }
  .top-nav {
    background: rgba(255,253,249,0.95); border-bottom: 1px solid #d6ccca;
    padding: 10px 36px; display: flex; justify-content: space-between; align-items: center;
    font-size: 12.5px; color: #3b1c20;
  }
  .nav-left, .nav-right { display: flex; gap: 18px; align-items: center; font-weight: 500; }
  .brand { font-family: 'Playfair Display', Georgia, serif; font-size: 20px; font-weight: 600; color: #2b181b; }
  .brand em { font-family: 'Caveat', cursive; font-style: normal; font-size: 25px; margin-left: 3px; }
  .pill-btn {
    border: 1px solid #3b1c20; border-radius: 999px; padding: 3px 13px; background: #fffdf9; font-size: 11.5px; font-weight: 600;
  }
  .center {
    flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center;
    text-align: center; padding: 0 70px;
  }
  .script-over { font-family: 'Caveat', cursive; font-size: 22px; color: #3b1c20; margin-bottom: 2px; }
  .caps-sub { font-size: 10px; letter-spacing: 1.4px; text-transform: uppercase; color: #5c373c; margin-bottom: 8px; }
  h1 {
    font-family: 'Playfair Display', Georgia, serif; font-weight: 400;
    font-size: 46px; line-height: 1.14; margin: 0 0 12px 0; color: #2b181b;
    background: rgba(255,253,249,0.88); padding: 6px 18px; border-radius: 14px;
  }
  h1 em { font-family: 'Caveat', cursive; font-style: normal; font-size: 56px; color: #3b1c20; margin: 0 4px; }
  .tag-blue {
    display: inline-block; background: #dcecf6; color: #2b181b;
    border-radius: 999px; padding: 3px 11px; font-size: 11.5px; font-weight: 600; vertical-align: middle; margin-right: 6px;
  }
  .heart { color: #8b1e2b; font-size: 32px; vertical-align: middle; margin-left: 4px; }
  .cta-pill {
    display: inline-block; background: #fcf4d4; border: 1.2px dashed #3b1c20;
    border-radius: 999px; padding: 6px 20px; font-size: 12.5px; font-weight: 600; color: #2b181b;
  }
  .ticker {
    background: #dcecf6; border-top: 1.2px solid #3b1c20;
    padding: 8px 20px; text-align: center; font-size: 12px; font-weight: 500; color: #2b181b;
    letter-spacing: 0.2px;
  }
</style></head>
<body>
  <div>
    <div class="olive-bar">Open-Science Research Paper &amp; Live Audit &bull; Independent Author (2026)</div>
    <div class="top-nav">
      <div class="nav-left"><span>Study 1 Audit</span><span>Study 2 RCT</span><span>Interactive Bot</span></div>
      <div class="brand">research <em>paper</em></div>
      <div class="nav-right"><span>Verified Lit (33)</span><span class="pill-btn">Read PDF</span></div>
    </div>
  </div>
  <div class="center">
    <div class="script-over">ai &amp; human psychology</div>
    <div class="caps-sub">(EMPIRICAL LLM BEHAVIOR AUDIT &bull; ZAVERIYA SALIM MULLA)</div>
    <h1>
      Is AI <em>Rewiring</em> the Human Mind?<br>
      <span class="tag-blue">evidence-led</span> <em>Psychological</em> Effects of AI Texts <span class="heart">&hearts;</span>
    </h1>
    <div class="cta-pill">480 Live LLM Rewrites &bull; Interactive Peer Study &bull; Pre-Registered Protocol</div>
  </div>
  <div class="ticker">
    AI-Mediated Communication &nbsp;&#10042;&nbsp; Emotional Amplification Audit &nbsp;&#10042;&nbsp; Self-Perception Theory &nbsp;&#10042;&nbsp; Affect Labeling &nbsp;&#10042;&nbsp; Open Data &amp; Code
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_hero_banner.png", 1200, 470)


def build_proof_strip() -> None:
    recs: dict[tuple[str, str, str], dict] = {}
    with RAW_JSONL.open("r", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r.get("status") == "ok" and r.get("finish_reason") == "STOP":
                recs[(r["stim_id"], r["model_requested"], r["condition"])] = r

    picks = [
        ("S02", "models/gemini-3.5-flash-lite", "Missed Call", "polaroid p1"),
        ("S08", "models/gemini-3.1-flash-lite-preview", "Cab Fare Split", "polaroid p2"),
        ("S06", "models/gemini-3.5-flash-lite", "Lunch Project Joke", "polaroid p3"),
    ]
    cards = []
    for sid, mod, label, cls in picks:
        r = recs[(sid, mod, "C_amplify")]
        orig = html.escape(r["original_text"])
        ai_txt = html.escape(r["raw_text"].replace("\n", " "))
        if len(ai_txt) > 220:
            ai_txt = ai_txt[:217].rsplit(" ", 1)[0] + "..."
        m_lbl = (r.get("model_version") or mod.replace("models/", "")).replace("-preview", "")
        ts = r["timestamp_utc"][:10]
        cards.append(f"""
        <div class="{cls}">
          <div class="p-top">{sid} &bull; {html.escape(label)}</div>
          <div class="p-orig"><strong>Human wrote:</strong> &ldquo;{orig}&rdquo;</div>
          <div class="p-ai"><strong>AI rewrote:</strong> &ldquo;{ai_txt}&rdquo;</div>
          <div class="p-sig">xoxo, {html.escape(m_lbl)} ({ts})</div>
        </div>""")

    doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Caveat:wght@600&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; width: 1200px; height: 500px; background: #3b1c20; color: #fffdf9;
    font-family: 'DM Sans', sans-serif; padding: 26px 38px;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #2b181b;
  }}
  .head {{ text-align: center; }}
  .eyebrow {{ font-size: 10.5px; letter-spacing: 1.6px; text-transform: uppercase; color: #fcf4d4; font-weight: 700; }}
  h2 {{ font-family: 'Playfair Display', Georgia, serif; font-weight: 400; font-size: 36px; margin: 4px 0 4px 0; }}
  h2 em {{ font-family: 'Caveat', cursive; font-style: normal; font-size: 46px; color: #f6dfea; }}
  .sub {{ font-size: 12.5px; color: #f3dce4; opacity: 0.92; margin: 0; }}
  .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; align-items: stretch; }}
  .polaroid {{
    background: #fffdf9; color: #2b181b; border: 1.2px solid #2b181b; border-radius: 3px;
    padding: 15px 16px 14px 16px; display: flex; flex-direction: column; justify-content: space-between;
    box-shadow: 0 10px 22px rgba(0,0,0,0.35); font-size: 12.5px; line-height: 1.42;
  }}
  .p1 {{ transform: rotate(-2.2deg); background: #fffdf9; }}
  .p2 {{ transform: rotate(1.1deg); background: #fcf4d4; }}
  .p3 {{ transform: rotate(-1.3deg); background: #f6dfea; }}
  .p-top {{
    font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.8px;
    color: #8b1e2b; border-bottom: 1px dashed #3b1c20; padding-bottom: 5px; margin-bottom: 7px;
  }}
  .p-orig {{ margin-bottom: 8px; color: #4a2e33; }}
  .p-ai {{ color: #2b181b; }}
  .p-sig {{
    font-family: 'Caveat', cursive; font-size: 17px; text-align: center; color: #3b1c20; margin-top: 8px; white-space: nowrap;
  }}
  .foot {{ text-align: center; font-size: 11px; color: #dcecf6; letter-spacing: 0.4px; }}
</style></head>
<body>
  <div class="head">
    <div class="eyebrow">REAL LOGGED API EXAMPLES &bull; HTTP 200 &bull; STUDY 1</div>
    <h2>Real Outputs, <em>Unfiltered</em> Emotion</h2>
    <p class="sub">When humans type calm everyday messages, emotional rewrite prompts add hurt &amp; drama the person never felt.</p>
  </div>
  <div class="grid">{''.join(cards)}</div>
  <div class="foot">&#10022; Every quote above comes directly from logged live model responses in study1/data/raw_outputs.jsonl &#10022;</div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_proof_strip.png", 1200, 500)


def build_aesthetic_chart() -> None:
    df = pd.read_csv(SCORED_CSV)
    stop_df = df[(df["status"] == "ok") & (df["finish_reason"] == "STOP")].copy()
    complete_models = [m for m, g in stop_df.groupby("model_requested") if len(g) >= 240]
    ok_df = stop_df[stop_df["model_requested"].isin(complete_models)].copy()
    models = sorted(ok_df["model_requested"].unique().tolist())

    plt.rcParams.update({
        "font.size": 10,
        "axes.facecolor": "#fffdf9",
        "figure.facecolor": "#fffdf9",
        "axes.edgecolor": "#3b1c20",
        "axes.labelcolor": "#2b181b",
        "text.color": "#2b181b",
        "xtick.color": "#2b181b",
        "ytick.color": "#2b181b",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.2), dpi=300)
    comps = ["added_emotional_claims", "added_intensifiers_absolutes", "added_blame_accusations", "added_fabricated_facts"]
    comp_labels = ["Emotional claims", "Intensifiers", "Added blame", "Fabricated facts"]
    comp_colors = ["#e7b7cc", "#f2dc8d", "#878f2e", "#3b1c20"]
    means_cond = ok_df.groupby("condition", observed=False)[comps].mean().reindex(COND_ORDER)
    x = np.arange(len(COND_ORDER))
    bottom = np.zeros(len(COND_ORDER))
    for col, lbl, c in zip(comps, comp_labels, comp_colors):
        vals = means_cond[col].to_numpy()
        axes[0].bar(x, vals, bottom=bottom, label=lbl, color=c, width=0.56, edgecolor="#3b1c20", linewidth=0.6)
        bottom += vals
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[0].set_ylabel("Mean Added Items per Rewrite")
    axes[0].set_title("A. Added Distortion Components", fontweight="bold")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")

    mod_colors = ["#878f2e", "#3b1c20"]
    mod_markers = ["o", "^"]
    for idx, m in enumerate(models):
        sub_m = ok_df[ok_df["model_requested"] == m]
        ys, errs = [], []
        for cond in COND_ORDER:
            arr = sub_m[sub_m["condition"] == cond]["total_added_distortion"].to_numpy()
            mn, lo, hi = bootstrap_ci(arr)
            ys.append(mn)
            errs.append([mn - lo, hi - mn])
        err_arr = np.array(errs).T
        offset = (idx - (len(models) - 1) / 2.0) * 0.16
        axes[1].errorbar(
            x + offset, ys, yerr=err_arr, marker=mod_markers[idx % 2], capsize=3.5, linewidth=2.0,
            label=m.replace("models/", "").replace("-preview", ""), color=mod_colors[idx % 2]
        )
    axes[1].axhline(0, linestyle="--", color="#b8a8a4", linewidth=0.9)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[1].set_ylabel("Total Added Distortion (95% CI)")
    axes[1].set_title("B. Model Comparison Across Prompts", fontweight="bold")
    axes[1].legend(frameon=False, fontsize=8, loc="upper left")

    sev_styles = [("mild", "Mild Drafts (n=30)", "#8b1e2b", "o"), ("moderate", "Moderate Drafts (n=30)", "#3b1c20", "s")]
    for idx, (sev, lbl, col, mk) in enumerate(sev_styles):
        sub_s = ok_df[ok_df["severity"] == sev]
        ys, errs = [], []
        for cond in COND_ORDER:
            arr = sub_s[sub_s["condition"] == cond]["delta_intensity_est"].to_numpy()
            mn, lo, hi = bootstrap_ci(arr)
            ys.append(mn)
            errs.append([mn - lo, hi - mn])
        err_arr = np.array(errs).T
        offset = -0.09 if idx == 0 else 0.09
        axes[2].errorbar(x + offset, ys, yerr=err_arr, marker=mk, capsize=3.5, linewidth=2.0, label=lbl, color=col)
    axes[2].axhline(0, linestyle="--", color="#b8a8a4", linewidth=0.9)
    axes[2].set_xticks(x)
    axes[2].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[2].set_ylabel("Intensity Shift (1-7 Scale)")
    axes[2].set_title("C. Intensity Shift by Draft Severity", fontweight="bold")
    axes[2].legend(frameon=False, fontsize=8, loc="upper left")
    plt.tight_layout()
    plt.savefig(ASSETS / "github_fig1_aesthetic.png", dpi=300, facecolor="#fffdf9")
    plt.close(fig)


def build_footer() -> None:
    doc = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Caveat:wght@600&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; width: 1200px; height: 150px; background: #3b1c20; color: #fffdf9;
    font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #2b181b;
  }
  .mid { flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px; }
  .mid span { font-family: 'Playfair Display', Georgia, serif; font-size: 32px; color: #f6dfea; }
  .mid em { font-family: 'Caveat', cursive; font-style: normal; font-size: 42px; color: #fcf4d4; }
  .bar {
    background: #fffdf9; color: #2b181b; border-top: 1.5px solid #3b1c20;
    padding: 8px 24px; display: flex; justify-content: space-between; align-items: center; font-size: 11.5px; font-weight: 700;
  }
  .pills { display: flex; gap: 8px; }
  .p { border: 1px solid #3b1c20; border-radius: 999px; padding: 2px 12px; background: #f6dfea; font-size: 11px; }
  .p.b { background: #dcecf6; }
  .p.y { background: #fcf4d4; }
</style></head>
<body>
  <div class="mid"><span>honest research,</span> <em>built with care &hearts;</em></div>
  <div class="bar">
    <span>ZAVERIYA SALIM MULLA &bull; THIRD YEAR AI &amp; DS &bull; INDIA</span>
    <div class="pills"><span class="p">EMAIL</span><span class="p b">LINKEDIN</span><span class="p y">ALL LINKS</span></div>
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_footer_banner.png", 1200, 150)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_hero()
    build_proof_strip()
    build_aesthetic_chart()
    build_footer()
    print("Generated all 4 Light Editorial GitHub assets in", ASSETS)


if __name__ == "__main__":
    main()
