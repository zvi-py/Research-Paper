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
import shutil
import subprocess
import tempfile
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from PIL import Image, ImageFilter

def build_leopard_tile(out_path: Path, w: int = 480, h: int = 240, seed: int = 7) -> str:
    """Create a seamless toroidal muted taupe/espresso leopard-fur tile matching the reference."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    base = np.zeros((h, w), dtype=np.float32)
    for k in range(1, 5):
        phx, phy = rng.uniform(0, 2 * np.pi, 2)
        base += (0.55 / k) * np.sin(2 * np.pi * k * xx / w + phx) * np.cos(2 * np.pi * k * yy / h + phy)
    base = (base - base.min()) / (base.max() - base.min() + 1e-6)

    r = 148 + 64 * base
    g = 128 + 58 * base
    b = 104 + 52 * base
    img = np.stack([r, g, b], axis=-1)

    n_spots = 38
    centers_x = rng.uniform(0, w, n_spots)
    centers_y = rng.uniform(0, h, n_spots)
    radii_a = rng.uniform(11.0, 20.0, n_spots)
    radii_b = radii_a * rng.uniform(0.65, 0.92, n_spots)
    angles = rng.uniform(0, np.pi, n_spots)
    gap_angles = rng.uniform(0, 2 * np.pi, n_spots)

    for cx, cy, ra, rb, ang, ga in zip(centers_x, centers_y, radii_a, radii_b, angles, gap_angles):
        dx = ((xx - cx + w / 2) % w) - w / 2
        dy = ((yy - cy + h / 2) % h) - h / 2
        xr = dx * np.cos(ang) + dy * np.sin(ang)
        yr = -dx * np.sin(ang) + dy * np.cos(ang)
        norm_r = np.sqrt((xr / ra) ** 2 + (yr / rb) ** 2)
        theta = np.arctan2(yr, xr)
        wobble = 0.14 * np.sin(3 * theta + ga) + 0.08 * np.cos(5 * theta - ga)
        nr = norm_r + wobble

        core = np.clip(1.0 - (nr / 0.72) ** 4, 0, 1)
        img[:, :, 0] = img[:, :, 0] * (1 - 0.52 * core) + 122 * (0.52 * core)
        img[:, :, 1] = img[:, :, 1] * (1 - 0.52 * core) + 92 * (0.52 * core)
        img[:, :, 2] = img[:, :, 2] * (1 - 0.52 * core) + 65 * (0.52 * core)

        ring = np.exp(-((nr - 0.88) ** 2) / 0.042)
        ang_diff = np.abs(np.arctan2(np.sin(theta - ga), np.cos(theta - ga)))
        ang_mask = np.clip((ang_diff - 0.48) * 2.5, 0.18, 1.0)
        ring_alpha = np.clip(ring * ang_mask * 0.94, 0, 0.95)
        img[:, :, 0] = img[:, :, 0] * (1 - ring_alpha) + 36 * ring_alpha
        img[:, :, 1] = img[:, :, 1] * (1 - ring_alpha) + 23 * ring_alpha
        img[:, :, 2] = img[:, :, 2] * (1 - ring_alpha) + 18 * ring_alpha

    for _ in range(28):
        fx, fy = rng.uniform(0, w), rng.uniform(0, h)
        fr = rng.uniform(3.2, 6.2)
        dx = ((xx - fx + w / 2) % w) - w / 2
        dy = ((yy - fy + h / 2) % h) - h / 2
        spot = np.clip(1.0 - (dx * dx + dy * dy) / (fr * fr), 0, 1)
        img[:, :, 0] = img[:, :, 0] * (1 - 0.85 * spot) + 34 * (0.85 * spot)
        img[:, :, 1] = img[:, :, 1] * (1 - 0.85 * spot) + 22 * (0.85 * spot)
        img[:, :, 2] = img[:, :, 2] * (1 - 0.85 * spot) + 18 * (0.85 * spot)

    hair = rng.normal(0, 11, (h, w // 2))
    hair = np.repeat(hair, 2, axis=1)
    img += hair[:, :, None]
    pil_img = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")
    pil_img = pil_img.filter(ImageFilter.GaussianBlur(radius=0.75))
    pil_img.save(out_path, optimize=True)
    return out_path.resolve().as_uri()


LEOPARD_URI = ""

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
    doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=Caveat:wght@600&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; width: 1200px; height: 515px;
    background-color: #fffdf9;
    background-image: radial-gradient(#2b181b 2px, transparent 2px);
    background-size: 52px 52px;
    font-family: 'DM Sans', sans-serif; color: #2b181b;
    display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #3b1c20;
  }}
  .leopard-top {{
    height: 108px;
    background-color: #9e846a;
    background-image: linear-gradient(rgba(32,18,14,0.28), rgba(32,18,14,0.28)), url('{LEOPARD_URI}');
    background-size: 260px 185px;
    border-bottom: 1.5px solid #3b1c20;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    text-align: center;
  }}
  .leopard-top .brand-w {{
    font-family: 'Playfair Display', Georgia, serif; font-size: 30px; font-weight: 600;
    color: #fffdf9; text-shadow: 0 2px 10px rgba(20,10,8,0.85); letter-spacing: 0.4px;
  }}
  .leopard-top .brand-w em {{
    font-family: 'Caveat', cursive; font-style: normal; font-size: 38px; color: #fcf4d4; margin-left: 4px;
  }}
  .leopard-top .sub-w {{
    font-size: 10px; letter-spacing: 2px; text-transform: uppercase;
    color: #f6dfea; font-weight: 700; text-shadow: 0 1px 6px rgba(20,10,8,0.9);
  }}
  .pill-nav {{
    background: #fffdf9; border-bottom: 1.2px solid #d6ccca;
    padding: 9px 36px; display: flex; justify-content: center; gap: 14px; align-items: center;
  }}
  .pill-btn {{
    border: 1.2px solid #3b1c20; border-radius: 999px; padding: 3px 15px; background: #fffdf9;
    font-size: 11px; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase; color: #2b181b;
  }}
  .pill-btn.pk {{ background: #f6dfea; }}
  .pill-btn.bt {{ background: #fcf4d4; }}
  .center {{
    flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center;
    text-align: center; padding: 0 60px;
  }}
  .script-over {{ font-family: 'Caveat', cursive; font-size: 22px; color: #3b1c20; margin-bottom: 2px; }}
  h1 {{
    font-family: 'Playfair Display', Georgia, serif; font-weight: 500;
    font-size: 44px; line-height: 1.14; margin: 0 0 11px 0; color: #2b181b;
    background: rgba(255,253,249,0.9); padding: 6px 18px; border-radius: 14px;
  }}
  h1 em {{ font-family: 'Caveat', cursive; font-style: normal; font-size: 54px; color: #8b1e2b; margin: 0 4px; }}
  .tag-blue {{
    display: inline-block; background: #dcecf6; color: #2b181b;
    border-radius: 999px; padding: 3px 11px; font-size: 11.5px; font-weight: 600; vertical-align: middle; margin-right: 6px;
  }}
  .cta-pill {{
    display: inline-block; background: #fcf4d4; border: 1.2px dashed #3b1c20;
    border-radius: 999px; padding: 5px 18px; font-size: 12px; font-weight: 600; color: #2b181b;
  }}
  .ticker {{
    background: #dcecf6; border-top: 1.2px solid #3b1c20;
    padding: 8px 20px; text-align: center; font-size: 12px; font-weight: 600; color: #2b181b;
  }}
</style></head>
<body>
  <div>
    <div class="leopard-top">
      <div class="brand-w">research <em>paper</em></div>
      <div class="sub-w">Zaveriya Salim Mulla &bull; AI &times; Human Psychology</div>
    </div>
    <div class="pill-nav">
      <span class="pill-btn pk">Study 1 (N=480)</span>
      <span class="pill-btn">Study 2 RCT</span>
      <span class="pill-btn bt">Live Demo</span>
      <span class="pill-btn">Verified Lit (33)</span>
      <span class="pill-btn">Read PDF</span>
    </div>
  </div>
  <div class="center">
    <div class="script-over">ai-mediated emotional expression</div>
    <h1>
      Is AI <em>Rewiring</em> the Human Mind?<br>
      <span class="tag-blue">evidence-led</span> Does It <em>Add</em> Feelings You Never Felt? &hearts;
    </h1>
    <div class="cta-pill">480 Live LLM Rewrites Audited &bull; Pre-Registered Protocol &bull; Open Code &amp; Data</div>
  </div>
  <div class="ticker">
    97.5% Emotional Amplification Rate &nbsp;&#10042;&nbsp; +2.49 Intensity Shift &nbsp;&#10042;&nbsp; Self-Perception vs. Affect Labeling
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_hero_banner.png", 1200, 515)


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
    doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Caveat:wght@600&family=DM+Sans:wght@500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; width: 1200px; height: 165px; background: #fffdf9; color: #2b181b;
    font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between;
    border: 1.5px solid #3b1c20;
  }}
  .mid {{
    flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px;
    background-color: #9e846a;
    background-image: linear-gradient(rgba(32,18,14,0.28), rgba(32,18,14,0.28)), url('{LEOPARD_URI}');
    background-size: 260px 185px;
  }}
  .mid span {{
    font-family: 'Playfair Display', Georgia, serif; font-size: 32px; color: #fffdf9;
    text-shadow: 0 2px 10px rgba(20,10,8,0.88);
  }}
  .mid em {{
    font-family: 'Caveat', cursive; font-style: normal; font-size: 42px; color: #fcf4d4;
    text-shadow: 0 2px 10px rgba(20,10,8,0.88);
  }}
  .bar {{
    background: #fffdf9; color: #2b181b; border-top: 1.5px solid #3b1c20;
    padding: 8px 24px; display: flex; justify-content: space-between; align-items: center; font-size: 11.5px; font-weight: 700;
  }}
  .pills {{ display: flex; gap: 8px; }}
  .p {{ border: 1px solid #3b1c20; border-radius: 999px; padding: 2px 12px; background: #f6dfea; font-size: 11px; }}
  .p.b {{ background: #dcecf6; }}
  .p.y {{ background: #fcf4d4; }}
</style></head>
<body>
  <div class="mid"><span>honest research,</span> <em>built with care &hearts;</em></div>
  <div class="bar">
    <span>ZAVERIYA SALIM MULLA &bull; THIRD YEAR AI &amp; DS &bull; INDIA</span>
    <div class="pills"><span class="p">EMAIL</span><span class="p b">LINKEDIN</span><span class="p y">ALL LINKS</span></div>
  </div>
</body></html>"""
    screenshot_html(doc, ASSETS / "github_footer_banner.png", 1200, 165)


def main() -> None:
    global LEOPARD_URI
    ASSETS.mkdir(parents=True, exist_ok=True)
    LEOPARD_URI = build_leopard_tile(ASSETS / "leopard_trim.png")
    build_hero()
    build_proof_strip()
    build_aesthetic_chart()
    build_footer()
    print("Generated seamless leopard tile + 4 Light Editorial GitHub assets in", ASSETS)


if __name__ == "__main__":
    main()
