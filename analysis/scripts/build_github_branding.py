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

def build_deer_tile(out_path: Path, w: int = 480, h: int = 240, seed: int = 11) -> str:
    """Create a seamless toroidal velvety spotted fawn/deer-skin tile."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    # Warm doe/fawn caramel-tan fur base with subtle mottled sheen
    base = np.zeros((h, w), dtype=np.float32)
    for k in range(1, 5):
        phx, phy = rng.uniform(0, 2 * np.pi, 2)
        base += (0.5 / k) * np.sin(2 * np.pi * k * xx / w + phx) * np.cos(2 * np.pi * k * yy / h + phy)
    base = (base - base.min()) / (base.max() - base.min() + 1e-6)

    # Velvety fawn undercoat (#a56a43 -> #c98e62)
    r = 166 + 38 * base
    g = 107 + 34 * base
    b = 67 + 28 * base
    img = np.stack([r, g, b], axis=-1)

    # Subtle darker warm russet streaks before cream fawn spots
    n_streaks = 16
    for sx, sy, sra, srb, sang in zip(
        rng.uniform(0, w, n_streaks),
        rng.uniform(0, h, n_streaks),
        rng.uniform(22, 42, n_streaks),
        rng.uniform(10, 18, n_streaks),
        rng.uniform(-0.35, 0.35, n_streaks),
    ):
        dx = ((xx - sx + w / 2) % w) - w / 2
        dy = ((yy - sy + h / 2) % h) - h / 2
        xr = dx * np.cos(sang) + dy * np.sin(sang)
        yr = -dx * np.sin(sang) + dy * np.cos(sang)
        fade = np.exp(-((xr / sra) ** 2 + (yr / srb) ** 2)) * 0.22
        img[:, :, 0] = img[:, :, 0] * (1 - fade) + 128 * fade
        img[:, :, 1] = img[:, :, 1] * (1 - fade) + 74 * fade
        img[:, :, 2] = img[:, :, 2] * (1 - fade) + 42 * fade

    # Scattered organic creamy-ivory fawn spots (slightly elongated along coat direction)
    n_spots = 62
    cx_list = rng.uniform(0, w, n_spots)
    cy_list = rng.uniform(0, h, n_spots)
    ra_list = rng.uniform(6.2, 13.5, n_spots)
    rb_list = ra_list * rng.uniform(0.58, 0.85, n_spots)
    ang_list = rng.uniform(-0.35, 0.35, n_spots)
    phase_list = rng.uniform(0, 2 * np.pi, n_spots)

    for cx, cy, ra, rb, ang, ph in zip(cx_list, cy_list, ra_list, rb_list, ang_list, phase_list):
        dx = ((xx - cx + w / 2) % w) - w / 2
        dy = ((yy - cy + h / 2) % h) - h / 2
        xr = dx * np.cos(ang) + dy * np.sin(ang)
        yr = -dx * np.sin(ang) + dy * np.cos(ang)
        theta = np.arctan2(yr, xr)
        wobble = 0.12 * np.sin(3 * theta + ph) + 0.06 * np.cos(5 * theta - ph)
        nr = np.maximum(0.0, np.sqrt((xr / ra) ** 2 + (yr / rb) ** 2) + wobble)

        # Soft velvety cream-ivory fawn spot (#faf1e4)
        spot = np.clip(1.0 - (nr ** 4.2), 0, 1) * 0.92
        img[:, :, 0] = img[:, :, 0] * (1 - spot) + 250 * spot
        img[:, :, 1] = img[:, :, 1] * (1 - spot) + 240 * spot
        img[:, :, 2] = img[:, :, 2] * (1 - spot) + 225 * spot

    # Soft fine horizontal-angled fur hair texture
    hair = rng.normal(0, 8.5, (h, w // 2))
    hair = np.repeat(hair, 2, axis=1)
    img += hair[:, :, None]

    pil_img = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")
    pil_img = pil_img.filter(ImageFilter.GaussianBlur(radius=0.8))
    pil_img.save(out_path, optimize=True)
    return out_path.resolve().as_uri()


DEER_URI = ""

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


FAWN_WHITE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 105" width="76" height="57">
  <g fill="#fffdf9" stroke="#2e1810" stroke-width="1.6" stroke-linejoin="round">
    <!-- Left & right gentle ears -->
    <path d="M68,26 C64,10 69,4 76,12 C80,18 79,25 76,30 Z"/>
    <path d="M90,26 C99,11 111,9 112,18 C113,27 104,35 95,36 Z"/>
    <!-- Inner ear dark cutouts -->
    <path d="M95,25 C101,17 107,16 107,21 C107,26 101,31 96,31 Z" fill="#5e3a26" stroke="none"/>
    <!-- Curled fawn body + tucked legs + tail -->
    <path d="M26,76 C20,76 14,72 18,69 C22,67 27,66 30,61 C36,46 53,42 71,48 C78,44 76,33 78,24 C81,17 91,18 96,26 C100,33 98,42 91,47 C89,52 94,59 102,65 C109,70 113,76 106,79 C96,82 82,81 74,78 C66,81 42,81 26,76 Z"/>
    <!-- Sweet nose & large innocent eye -->
    <circle cx="74" cy="40" r="3.4" fill="#2b1710" stroke="none"/>
    <ellipse cx="89" cy="34" rx="4.2" ry="4.8" fill="#2b1710" stroke="none"/>
    <circle cx="90.3" cy="32.4" r="1.4" fill="#fffdf9" stroke="none"/>
    <!-- Tucked hoof & leg crease -->
    <path d="M72,77 C79,72 91,71 101,75" fill="none" stroke="#5e3a26" stroke-width="2" stroke-linecap="round"/>
    <path d="M84,79 L90,82 L94,78 Z" fill="#2b1710" stroke="none"/>
    <!-- Cute fawn spots on back -->
    <circle cx="46" cy="57" r="2.6" fill="#7c4f33" stroke="none"/>
    <circle cx="55" cy="54" r="2.2" fill="#7c4f33" stroke="none"/>
    <circle cx="63" cy="58" r="2.5" fill="#7c4f33" stroke="none"/>
    <circle cx="40" cy="64" r="2.3" fill="#7c4f33" stroke="none"/>
    <circle cx="50" cy="65" r="2.7" fill="#7c4f33" stroke="none"/>
    <circle cx="59" cy="67" r="2.1" fill="#7c4f33" stroke="none"/>
  </g>
</svg>"""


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
    height: 128px;
    background-color: #b4784f;
    background-image: linear-gradient(rgba(36,18,10,0.28), rgba(36,18,10,0.28)), url('{DEER_URI}');
    background-size: 260px 185px;
    border-bottom: 1.5px solid #3b1c20;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    text-align: center;
  }}
  .leopard-top svg {{
    filter: drop-shadow(0 2px 6px rgba(24,12,8,0.65));
    margin-bottom: 2px;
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
      {FAWN_WHITE_SVG}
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
    background-color: #b4784f;
    background-image: linear-gradient(rgba(48,24,14,0.20), rgba(48,24,14,0.20)), url('{DEER_URI}');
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
    global DEER_URI
    ASSETS.mkdir(parents=True, exist_ok=True)
    DEER_URI = build_deer_tile(ASSETS / "deer_trim.png")
    build_hero()
    build_proof_strip()
    build_aesthetic_chart()
    build_footer()
    print("Generated seamless deer-skin tile + 4 Light Editorial GitHub assets in", ASSETS)


if __name__ == "__main__":
    main()
