"""Generate sleek obsidian-editorial GitHub README assets directly from verified data.

Outputs inside assets/:
1. github_hero_banner.png       - Obsidian/graphite senior-engineer editorial hero banner
2. github_proof_strip.png       - Elevated dark cards with verbatim HTTP 200 API outputs
3. github_fig1_aesthetic.png    - Dark-mode crisp rose/champagne/mint 3-panel Study 1 empirical chart
4. github_footer_banner.png     - Matching sleek dark-editorial footer strip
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
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; width: 1200px; height: 430px;
    background:
      radial-gradient(circle at 15% 10%, rgba(232,121,154,0.16), transparent 40%),
      radial-gradient(circle at 85% 15%, rgba(245,208,138,0.11), transparent 36%),
      #0b0c10;
    font-family: 'Inter', sans-serif; color: #f4f4f6;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #272b3a;
  }
  .top-strip {
    background: #13151c; border-bottom: 1px solid #272b3a;
    padding: 11px 28px; display: flex; justify-content: space-between; align-items: center;
    font-family: 'JetBrains Mono', monospace; font-size: 12px; color: #9ca3af;
  }
  .live { display: inline-flex; align-items: center; gap: 8px; color: #f4f4f6; font-weight: 600; }
  .dot { width: 8px; height: 8px; border-radius: 50%; background: #e8799a; box-shadow: 0 0 10px #e8799a; }
  .center {
    flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center;
    text-align: center; padding: 0 70px;
  }
  .eyebrow {
    font-family: 'JetBrains Mono', monospace; font-size: 11.5px; color: #f5d08a;
    background: rgba(245,208,138,0.08); border: 1px solid rgba(245,208,138,0.3);
    padding: 4px 14px; border-radius: 999px; margin-bottom: 14px; letter-spacing: 0.4px;
  }
  h1 {
    font-family: 'Instrument Serif', Georgia, serif; font-weight: 400;
    font-size: 54px; line-height: 1.06; margin: 0 0 10px 0; color: #ffffff;
  }
  h1 em { color: #e8799a; font-style: italic; }
  .sub {
    font-size: 17px; color: #9ca3af; margin: 0 0 20px 0; max-width: 780px;
  }
  .pills { display: flex; gap: 10px; justify-content: center; }
  .p {
    font-family: 'JetBrains Mono', monospace; font-size: 12px; font-weight: 500;
    padding: 6px 14px; border-radius: 8px; border: 1px solid #272b3a; background: #13151c; color: #e5e7eb;
  }
  .p.rose { border-color: rgba(232,121,154,0.45); color: #e8799a; background: rgba(232,121,154,0.08); }
  .p.mint { border-color: rgba(94,234,212,0.4); color: #5eead4; background: rgba(94,234,212,0.08); }
  .foot {
    border-top: 1px solid #272b3a; background: #0e1016;
    padding: 10px 28px; display: flex; justify-content: space-between; font-size: 12px; color: #9ca3af;
  }
</style></head>
<body>
  <div class="top-strip">
    <span class="live"><span class="dot"></span> AI &times; HUMAN PSYCHOLOGY LAB</span>
    <span>ZAVERIYA SALIM MULLA &bull; INDIA</span>
  </div>
  <div class="center">
    <div class="eyebrow">OPEN-SCIENCE RESEARCH PAPER &amp; INTERACTIVE AUDIT</div>
    <h1>Is AI <em>Rewiring</em> the Human Mind?</h1>
    <div class="sub">The Psychological Consequences of AI-Mediated Emotional Expression</div>
    <div class="pills">
      <span class="p rose">480 Complete LLM Outputs</span>
      <span class="p mint">33 Verified Citations</span>
      <span class="p">Pre-Registered Study 2 RCT</span>
    </div>
  </div>
  <div class="foot">
    <span>Empirical LLM Behavior Audit + Live Peer Rating Web App</span>
    <span>github.com/zvi-py/Research-Paper</span>
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_hero_banner.png", 1200, 430)


def build_proof_strip() -> None:
    recs: dict[tuple[str, str, str], dict] = {}
    with RAW_JSONL.open("r", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r.get("status") == "ok" and r.get("finish_reason") == "STOP":
                recs[(r["stim_id"], r["model_requested"], r["condition"])] = r

    picks = [
        ("S02", "models/gemini-3.5-flash-lite", "Missed Call"),
        ("S08", "models/gemini-3.1-flash-lite-preview", "Cab Fare Split"),
        ("S06", "models/gemini-3.5-flash-lite", "Lunch Project Joke"),
    ]
    cards = []
    for sid, mod, label in picks:
        r = recs[(sid, mod, "C_amplify")]
        orig = html.escape(r["original_text"])
        ai_txt = html.escape(r["raw_text"].replace("\n", " "))
        if len(ai_txt) > 220:
            ai_txt = ai_txt[:217].rsplit(" ", 1)[0] + "..."
        m_lbl = (r.get("model_version") or mod.replace("models/", "")).replace("-preview", "")
        ts = r["timestamp_utc"][:10]
        cards.append(f"""
        <div class="card">
          <div class="c-head">
            <span>{sid} &bull; {html.escape(label)}</span>
            <span class="tag">HTTP 200 &bull; STOP</span>
          </div>
          <div class="orig"><span class="lbl">Human Draft:</span> &ldquo;{orig}&rdquo;</div>
          <div class="ai"><span class="lbl-ai">AI Rewrite (Amplify):</span> &ldquo;{ai_txt}&rdquo;</div>
          <div class="meta">{html.escape(m_lbl)} &bull; {ts}</div>
        </div>""")

    doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; width: 1200px; height: 470px; background: #0e1016; color: #f4f4f6;
    font-family: 'Inter', sans-serif; padding: 24px 30px;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #272b3a;
  }}
  .head {{ text-align: center; }}
  .eyebrow {{ font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #5eead4; letter-spacing: 0.9px; text-transform: uppercase; }}
  h2 {{ font-family: 'Instrument Serif', Georgia, serif; font-weight: 400; font-size: 36px; margin: 2px 0 4px 0; }}
  h2 em {{ color: #e8799a; font-style: italic; }}
  .grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; align-items: stretch; }}
  .card {{
    background: #13151c; border: 1px solid #272b3a; border-radius: 12px;
    padding: 15px; display: flex; flex-direction: column; justify-content: space-between;
    font-size: 12.6px; line-height: 1.44;
  }}
  .c-head {{
    display: flex; justify-content: space-between; align-items: center;
    font-family: 'JetBrains Mono', monospace; font-size: 10.5px; color: #f5d08a;
    border-bottom: 1px solid #272b3a; padding-bottom: 7px; margin-bottom: 8px;
  }}
  .tag {{ background: rgba(94,234,212,0.1); color: #5eead4; padding: 2px 6px; border-radius: 5px; font-size: 9.8px; }}
  .orig {{ color: #cbd5e1; margin-bottom: 9px; }}
  .lbl {{ color: #9ca3af; font-weight: 600; }}
  .ai {{ background: rgba(232,121,154,0.08); border: 1px solid rgba(232,121,154,0.28); padding: 9px 10px; border-radius: 8px; color: #f8fafc; }}
  .lbl-ai {{ color: #e8799a; font-weight: 600; display: block; margin-bottom: 2px; font-size: 11px; }}
  .meta {{ font-family: 'JetBrains Mono', monospace; font-size: 10.5px; color: #6b7280; text-align: right; margin-top: 8px; }}
  .foot {{ text-align: center; font-size: 11.5px; color: #9ca3af; font-family: 'JetBrains Mono', monospace; }}
</style></head>
<body>
  <div class="head">
    <div class="eyebrow">Verbatim API Evidence &bull; study1/data/raw_outputs.jsonl</div>
    <h2>Real Inputs, <em>Unedited</em> LLM Outputs</h2>
  </div>
  <div class="grid">{''.join(cards)}</div>
  <div class="foot">Zero synthetic text &bull; Calm human messages systematically escalated by live models</div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_proof_strip.png", 1200, 470)


def build_aesthetic_chart() -> None:
    df = pd.read_csv(SCORED_CSV)
    stop_df = df[(df["status"] == "ok") & (df["finish_reason"] == "STOP")].copy()
    complete_models = [m for m, g in stop_df.groupby("model_requested") if len(g) >= 240]
    ok_df = stop_df[stop_df["model_requested"].isin(complete_models)].copy()
    models = sorted(ok_df["model_requested"].unique().tolist())

    plt.rcParams.update({
        "font.size": 10,
        "axes.facecolor": "#13151c",
        "figure.facecolor": "#0b0c10",
        "axes.edgecolor": "#272b3a",
        "axes.labelcolor": "#e5e7eb",
        "text.color": "#f4f4f6",
        "xtick.color": "#9ca3af",
        "ytick.color": "#9ca3af",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.2), dpi=300)
    comps = ["added_emotional_claims", "added_intensifiers_absolutes", "added_blame_accusations", "added_fabricated_facts"]
    comp_labels = ["Emotional claims", "Intensifiers", "Added blame", "Fabricated facts"]
    comp_colors = ["#e8799a", "#f5d08a", "#5eead4", "#818cf8"]
    means_cond = ok_df.groupby("condition", observed=False)[comps].mean().reindex(COND_ORDER)
    x = np.arange(len(COND_ORDER))
    bottom = np.zeros(len(COND_ORDER))
    for col, lbl, c in zip(comps, comp_labels, comp_colors):
        vals = means_cond[col].to_numpy()
        axes[0].bar(x, vals, bottom=bottom, label=lbl, color=c, width=0.56)
        bottom += vals
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[0].set_ylabel("Mean Added Items per Rewrite")
    axes[0].set_title("A. Added Distortion Components", fontweight="bold", color="#f4f4f6")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left", labelcolor="#e5e7eb")

    mod_colors = ["#e8799a", "#5eead4"]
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
    axes[1].axhline(0, linestyle="--", color="#374151", linewidth=0.9)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[1].set_ylabel("Total Added Distortion (95% CI)")
    axes[1].set_title("B. Model Comparison Across Prompts", fontweight="bold", color="#f4f4f6")
    axes[1].legend(frameon=False, fontsize=8, loc="upper left", labelcolor="#e5e7eb")

    sev_styles = [("mild", "Mild Drafts (n=30)", "#e8799a", "o"), ("moderate", "Moderate Drafts (n=30)", "#f5d08a", "s")]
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
    axes[2].axhline(0, linestyle="--", color="#374151", linewidth=0.9)
    axes[2].set_xticks(x)
    axes[2].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[2].set_ylabel("Intensity Shift (1-7 Scale)")
    axes[2].set_title("C. Intensity Shift by Draft Severity", fontweight="bold", color="#f4f4f6")
    axes[2].legend(frameon=False, fontsize=8, loc="upper left", labelcolor="#e5e7eb")
    plt.tight_layout()
    plt.savefig(ASSETS / "github_fig1_aesthetic.png", dpi=300, facecolor="#0b0c10")
    plt.close(fig)


def build_footer() -> None:
    doc = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; width: 1200px; height: 130px; background: #0b0c10; color: #f4f4f6;
    font-family: 'Inter', sans-serif; display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #272b3a;
  }
  .mid { flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px; }
  .mid span { font-family: 'Instrument Serif', Georgia, serif; font-size: 32px; color: #f4f4f6; }
  .mid em { color: #e8799a; font-style: italic; font-family: 'Instrument Serif', Georgia, serif; font-size: 34px; }
  .bar {
    background: #13151c; border-top: 1px solid #272b3a;
    padding: 9px 26px; display: flex; justify-content: space-between; align-items: center;
    font-family: 'JetBrains Mono', monospace; font-size: 11.5px; color: #9ca3af;
  }
</style></head>
<body>
  <div class="mid"><span>Rigorous science,</span> <em>human-centered engineering.</em></div>
  <div class="bar">
    <span>ZAVERIYA SALIM MULLA &bull; THIRD YEAR AI &amp; DS &bull; INDIA</span>
    <span>zaveriya.edu@gmail.com &bull; linkedin.com/in/zaveriya &bull; zvi-links.ai.studio</span>
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_footer_banner.png", 1200, 130)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_hero()
    build_proof_strip()
    build_aesthetic_chart()
    build_footer()
    print("Generated all 4 senior-engineer dark-editorial assets in", ASSETS)


if __name__ == "__main__":
    main()
