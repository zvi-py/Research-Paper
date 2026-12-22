"""Generate editorial blush/ivory/espresso GitHub README assets directly from verified data.

Outputs inside assets/:
1. github_hero_banner.png       - Polka-dot ivory editorial hero banner
2. github_proof_strip.png       - Deep espresso Polaroid card strip with verbatim API outputs
3. github_fig1_aesthetic.png    - Espresso/blush/butter 3-panel Study 1 empirical chart
4. github_footer_banner.png     - Matching espresso editorial footer strip
"""

from __future__ import annotations

import html
import json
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
    with tempfile.TemporaryDirectory() as td:
        cmd = [
            str(EDGE_EXE),
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={td}",
            f"--window-size={width},{height}",
            f"--screenshot={out_png}",
            tmp_html.resolve().as_uri(),
        ]
        subprocess.run(cmd, capture_output=True, text=True, timeout=45, check=True)
    tmp_html.unlink(missing_ok=True)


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
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Caveat:wght@600&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; width: 1200px; height: 470px;
    background-color: #fffdf9;
    background-image: radial-gradient(#3b1c20 1.6px, transparent 1.6px);
    background-size: 46px 46px;
    font-family: 'DM Sans', sans-serif; color: #2b181b;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 2px solid #3b1c20;
  }
  .top-strip {
    background: #fcf6da; border-bottom: 1.5px solid #3b1c20;
    padding: 9px 24px; display: flex; justify-content: space-between; align-items: center;
    font-size: 12.5px; letter-spacing: 0.6px; text-transform: uppercase; font-weight: 700;
  }
  .pill {
    border: 1.2px solid #3b1c20; border-radius: 999px; padding: 3px 13px; background: #fffdf9; font-size: 11.5px;
  }
  .center {
    flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center;
    text-align: center; padding: 0 60px;
  }
  .card {
    background: rgba(255,253,249,0.95); border: 1.5px solid #3b1c20; border-radius: 22px;
    padding: 28px 46px; max-width: 960px; position: relative;
  }
  .tag-blush {
    display: inline-block; background: #fcebf1; border: 1.2px solid #3b1c20; border-radius: 999px;
    padding: 4px 16px; font-size: 12px; font-weight: 700; letter-spacing: 0.5px; margin-bottom: 12px;
  }
  h1 {
    font-family: 'Playfair Display', Georgia, serif; font-weight: 500;
    font-size: 42px; line-height: 1.14; margin: 0 0 10px 0; color: #2b181b;
  }
  h1 em {
    font-family: 'Caveat', cursive; font-style: normal; font-size: 52px; color: #5c2633; margin: 0 5px;
  }
  .sub {
    font-size: 17px; color: #5c373c; margin: 0 0 16px 0;
  }
  .meta-pills {
    display: flex; gap: 10px; justify-content: center; flex-wrap: wrap;
  }
  .mpill {
    border: 1.2px solid #3b1c20; border-radius: 999px; padding: 5px 15px; font-size: 12.5px; font-weight: 700;
  }
  .mpill.dark { background: #3b1c20; color: #fffdf9; }
  .mpill.pink { background: #fcebf1; }
  .mpill.butter { background: #fcf6da; }
  .ticker {
    background: #fcebf1; border-top: 1.5px solid #3b1c20;
    padding: 9px 20px; text-align: center; font-size: 12.5px; font-weight: 700; letter-spacing: 0.5px; color: #3b1c20;
  }
</style></head>
<body>
  <div class="top-strip">
    <span>Zaveriya Salim Mulla &bull; Research Paper</span>
    <span class="pill">Open Science &bull; 480 Live LLM Audits</span>
  </div>
  <div class="center">
    <div class="card">
      <div class="tag-blush">AI-MEDIATED COMMUNICATION &amp; PSYCHOLOGY</div>
      <h1>Is AI <em>Rewiring</em> the Human Mind?</h1>
      <div class="sub">The Psychological Consequences of AI-Mediated Emotional Expression</div>
      <div class="meta-pills">
        <span class="mpill dark">480 Complete LLM Outputs</span>
        <span class="mpill pink">33 Verified Citations</span>
        <span class="mpill butter">Pre-Registered Study 2 RCT</span>
      </div>
    </div>
  </div>
  <div class="ticker">
    AI &amp; Data Science &hearts; Human Psychology &bull; Independent Open-Access Research &bull; India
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
        ("S08", "models/gemini-3.1-flash-lite-preview", "Splitting Cab Fare", "polaroid p2"),
        ("S06", "models/gemini-3.5-flash-lite", "Lunch Project Joke", "polaroid p3"),
    ]
    cards = []
    for sid, mod, label, cls in picks:
        r = recs[(sid, mod, "C_amplify")]
        orig = html.escape(r["original_text"])
        ai_txt = html.escape(r["raw_text"].replace("\n", " "))
        if len(ai_txt) > 225:
            ai_txt = ai_txt[:222].rsplit(" ", 1)[0] + "..."
        m_lbl = (r.get("model_version") or mod.replace("models/", "")).replace("-preview", "")
        ts = r["timestamp_utc"][:10]
        cards.append(f"""
        <div class="{cls}">
          <div class="p-top">{sid} &bull; {html.escape(label)}</div>
          <div class="p-orig"><strong>Human wrote:</strong> &ldquo;{orig}&rdquo;</div>
          <div class="p-ai"><strong>AI rewrote (<em>Amplify</em>):</strong> &ldquo;{ai_txt}&rdquo;</div>
          <div class="p-sig">&mdash; {html.escape(m_lbl)} ({ts})</div>
        </div>""")

    doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;1,500&family=Caveat:wght@600&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; width: 1200px; height: 500px; background: #3b1c20; color: #fffdf9;
    font-family: 'DM Sans', sans-serif; padding: 26px 34px;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 2px solid #2b181b;
  }}
  .head {{ text-align: center; }}
  .eyebrow {{ font-size: 11px; letter-spacing: 1.5px; text-transform: uppercase; color: #f7c7da; font-weight: 700; }}
  h2 {{
    font-family: 'Playfair Display', Georgia, serif; font-weight: 500; font-size: 32px; margin: 4px 0 4px 0;
  }}
  h2 em {{ font-family: 'Caveat', cursive; font-style: normal; font-size: 40px; color: #fcebf1; }}
  .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; align-items: stretch; }}
  .polaroid {{
    background: #fffdf9; color: #2b181b; border: 1.5px solid #2b181b; border-radius: 6px;
    padding: 15px 16px 14px 16px; display: flex; flex-direction: column; justify-content: space-between;
    box-shadow: 0 8px 20px rgba(0,0,0,0.32); font-size: 12.6px; line-height: 1.42;
  }}
  .p1 {{ transform: rotate(-1.2deg); background: #fffdf9; }}
  .p2 {{ transform: rotate(0.9deg); background: #fcf6da; }}
  .p3 {{ transform: rotate(-0.8deg); background: #fcebf1; }}
  .p-top {{
    font-size: 10.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.6px;
    color: #5c2633; border-bottom: 1px dashed #3b1c20; padding-bottom: 5px; margin-bottom: 7px;
  }}
  .p-orig {{ margin-bottom: 8px; color: #4a2e33; }}
  .p-ai {{ color: #1f0d10; }}
  .p-sig {{
    font-family: 'Caveat', cursive; font-size: 19px; text-align: right; color: #5c2633; margin-top: 8px;
  }}
  .foot {{ text-align: center; font-size: 11.5px; color: #f3dce4; opacity: 0.9; }}
</style></head>
<body>
  <div class="head">
    <div class="eyebrow">Verbatim HTTP 200 API Evidence &bull; Logged in study1/data/raw_outputs.jsonl</div>
    <h2>Real Outputs, <em>Unedited</em> Proof</h2>
  </div>
  <div class="grid">{''.join(cards)}</div>
  <div class="foot">Zero synthetic text &bull; Side-by-side comparison of calm human drafts vs. live AI emotional amplification</div>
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
    comp_colors = ["#c96c8e", "#e8bf5a", "#6e2e3d", "#3b1c20"]
    means_cond = ok_df.groupby("condition", observed=False)[comps].mean().reindex(COND_ORDER)
    x = np.arange(len(COND_ORDER))
    bottom = np.zeros(len(COND_ORDER))
    for col, lbl, c in zip(comps, comp_labels, comp_colors):
        vals = means_cond[col].to_numpy()
        axes[0].bar(x, vals, bottom=bottom, label=lbl, color=c, width=0.56, edgecolor="#3b1c20", linewidth=0.5)
        bottom += vals
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[0].set_ylabel("Mean Added Items per Rewrite")
    axes[0].set_title("A. Added Distortion Components", fontweight="bold")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")

    mod_colors = ["#c96c8e", "#3b1c20"]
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
    axes[1].axhline(0, linestyle="--", color="#a38288", linewidth=0.9)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[1].set_ylabel("Total Added Distortion (95% CI)")
    axes[1].set_title("B. Model Comparison Across Prompts", fontweight="bold")
    axes[1].legend(frameon=False, fontsize=8, loc="upper left")

    sev_styles = [("mild", "Mild Drafts (n=30)", "#c96c8e", "o"), ("moderate", "Moderate Drafts (n=30)", "#3b1c20", "s")]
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
    axes[2].axhline(0, linestyle="--", color="#a38288", linewidth=0.9)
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
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;1,500&family=Caveat:wght@600&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; width: 1200px; height: 150px; background: #3b1c20; color: #fffdf9;
    font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between;
    border: 2px solid #2b181b;
  }
  .mid { flex: 1; display: flex; align-items: center; justify-content: center; gap: 14px; }
  .mid span { font-family: 'Playfair Display', Georgia, serif; font-size: 32px; color: #fcebf1; }
  .mid em { font-family: 'Caveat', cursive; font-style: normal; font-size: 40px; color: #fcf6da; }
  .bar {
    background: #fffdf9; color: #2b181b; border-top: 1.5px solid #3b1c20;
    padding: 8px 24px; display: flex; justify-content: space-between; align-items: center; font-size: 12px; font-weight: 700;
  }
  .pills { display: flex; gap: 8px; }
  .p { border: 1px solid #3b1c20; border-radius: 999px; padding: 2px 11px; background: #fcebf1; font-size: 11px; }
</style></head>
<body>
  <div class="mid"><span>thoughtful science,</span> <em>built with care</em></div>
  <div class="bar">
    <span>ZAVERIYA SALIM MULLA &bull; INDEPENDENT AI &amp; PSYCHOLOGY RESEARCH</span>
    <div class="pills"><span class="p">EMAIL</span><span class="p">LINKEDIN</span><span class="p">ALL LINKS</span></div>
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_footer_banner.png", 1200, 150)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_hero()
    build_proof_strip()
    build_aesthetic_chart()
    build_footer()
    print("Generated all 4 GitHub aesthetic assets in", ASSETS)


if __name__ == "__main__":
    main()
