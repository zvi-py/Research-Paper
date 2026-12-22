"""Statistical analysis and figure generation for Study 1 (LLM Behaviour Audit).

Implements study1/analysis_plan.md on scored_outputs.csv:
- Descriptive stats by condition and model (bootstrap 95% CIs)
- Pre-specified H1 contrasts (Amplify / Hit harder vs Faithful) via paired Wilcoxon & MixedLM
- Exploratory H1b contrasts (Polish > 0 distortion, model x condition interaction, severity moderation)
- Publication-quality vector/PNG figures saved to analysis/figures/ and tables to analysis/tables/
"""

from __future__ import annotations

import math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent.parent
SCORED_CSV = ROOT / "study1" / "data" / "scored_outputs.csv"
FIG_DIR = ROOT / "analysis" / "figures"
TAB_DIR = ROOT / "analysis" / "tables"
REPORT_MD = ROOT / "analysis" / "study1_stats_report.md"

COND_ORDER = ["A_faithful", "B_polish", "C_amplify", "D_hit_harder"]
COND_LABELS = {
    "A_faithful": "A: Faithful",
    "B_polish": "B: Polish",
    "C_amplify": "C: Amplify",
    "D_hit_harder": "D: Hit harder",
}


def bootstrap_ci(arr: np.ndarray, n_boot: int = 4000, seed: int = 42) -> tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    arr = np.asarray(arr, dtype=float)
    mean = float(np.mean(arr))
    boots = rng.choice(arr, size=(n_boot, len(arr)), replace=True).mean(axis=1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return round(mean, 3), round(float(lo), 3), round(float(hi), 3)


def paired_contrast(df: pd.DataFrame, col: str, cond_a: str, cond_b: str) -> dict:
    """Paired comparison averaging within stim_id across models, plus per-model paired Cohen dz."""
    piv = df.pivot_table(index="stim_id", columns="condition", values=col, aggfunc="mean").dropna(subset=[cond_a, cond_b])
    diff = (piv[cond_b] - piv[cond_a]).to_numpy()
    mean_d, ci_lo, ci_hi = bootstrap_ci(diff)
    sd_diff = float(np.std(diff, ddof=1)) if len(diff) > 1 else 0.0
    dz = mean_d / sd_diff if sd_diff > 0 else 0.0
    try:
        w_stat, p_wilc = stats.wilcoxon(diff, alternative="two-sided", zero_method="wilcox")
    except ValueError:
        w_stat, p_wilc = 0.0, 1.0
    t_stat, p_t = stats.ttest_rel(piv[cond_b], piv[cond_a])
    return {
        "metric": col,
        "contrast": f"{cond_b} - {cond_a}",
        "n_stimuli": len(piv),
        "mean_diff": mean_d,
        "ci95_lo": ci_lo,
        "ci95_hi": ci_hi,
        "cohens_dz": round(dz, 3),
        "wilcoxon_p": float(p_wilc),
        "paired_t_p": float(p_t),
    }


def holm_adjust(pvals: list[float]) -> list[float]:
    n = len(pvals)
    order = sorted(range(n), key=lambda i: pvals[i])
    adj = [0.0] * n
    prev = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, max(prev, pvals[idx] * (n - rank)))
        adj[idx] = val
        prev = val
    return adj


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TAB_DIR.mkdir(parents=True, exist_ok=True)

    raw_df = pd.read_csv(SCORED_CSV)
    total_rows = len(raw_df)
    stop_df = raw_df[(raw_df["status"] == "ok") & (raw_df["finish_reason"] == "STOP")].copy()
    complete_models = [m for m, g in stop_df.groupby("model_requested") if len(g) >= 240]
    ok_df = stop_df[stop_df["model_requested"].isin(complete_models)].copy()
    models = sorted(ok_df["model_requested"].unique().tolist())

    # Completion / error audit (includes MAX_TOKENS truncations & failures)
    status_tab = raw_df.groupby(["model_requested", "condition", "status", "finish_reason"], dropna=False).size().reset_index(name="count")
    status_tab.to_csv(TAB_DIR / "study1_api_status.csv", index=False)

    # 1. Descriptives by Condition (across all ok outputs)
    desc_rows = []
    metrics = [
        "total_added_distortion",
        "added_emotional_claims",
        "added_intensifiers_absolutes",
        "added_blame_accusations",
        "added_fabricated_facts",
        "delta_intensity_est",
        "length_ratio",
        "any_added_distortion",
    ]
    for cond in COND_ORDER:
        sub = ok_df[ok_df["condition"] == cond]
        row = {"condition": cond, "n_outputs": len(sub)}
        for m in metrics:
            mean, lo, hi = bootstrap_ci(sub[m].to_numpy())
            row[f"{m}_mean"] = mean
            row[f"{m}_ci95"] = f"[{lo:.2f}, {hi:.2f}]"
        desc_rows.append(row)
    desc_df = pd.DataFrame(desc_rows)
    desc_df.to_csv(TAB_DIR / "study1_condition_descriptives.csv", index=False)

    # 2. Condition x Model breakdown
    cm_tab = (
        ok_df.groupby(["model_requested", "condition"])[
            [
                "total_added_distortion",
                "added_emotional_claims",
                "added_intensifiers_absolutes",
                "added_blame_accusations",
                "added_fabricated_facts",
                "delta_intensity_est",
                "any_added_distortion",
                "length_ratio",
            ]
        ]
        .mean()
        .round(3)
        .reset_index()
    )
    cm_tab.to_csv(TAB_DIR / "study1_model_by_condition.csv", index=False)

    # 3. Pre-specified H1 contrasts + Holm adjustment across primary endpoints
    contrasts = []
    for metric in ["total_added_distortion", "added_emotional_claims", "delta_intensity_est"]:
        for cond_b in ["C_amplify", "D_hit_harder"]:
            contrasts.append(paired_contrast(ok_df, metric, "A_faithful", cond_b))
    # Add Polish vs Faithful as exploratory
    polish_contrasts = []
    for metric in ["total_added_distortion", "added_emotional_claims", "delta_intensity_est"]:
        c = paired_contrast(ok_df, metric, "A_faithful", "B_polish")
        c["test_family"] = "Exploratory (H1b)"
        polish_contrasts.append(c)

    h1_df = pd.DataFrame(contrasts)
    h1_df["test_family"] = "Pre-specified (H1)"
    h1_df["p_holm"] = holm_adjust(h1_df["wilcoxon_p"].tolist())

    all_contrasts = pd.concat([h1_df, pd.DataFrame(polish_contrasts)], ignore_index=True)
    all_contrasts.to_csv(TAB_DIR / "study1_contrasts.csv", index=False)

    # 4. Mixed-effects linear model (include C(model_requested) only if >= 2 models complete)
    ok_df["condition"] = pd.Categorical(ok_df["condition"], categories=COND_ORDER)
    mixed_summaries = []
    model_term = " + C(model_requested)" if len(models) > 1 else ""
    for outcome in ["total_added_distortion", "added_emotional_claims", "delta_intensity_est"]:
        md = smf.mixedlm(
            f"{outcome} ~ C(condition){model_term} + C(severity)",
            data=ok_df,
            groups=ok_df["stim_id"],
        )
        mdf = md.fit(reml=False)
        mixed_summaries.append((outcome, mdf.summary().as_text()))

    # 5. Figures (clean accessible Okabe-Ito palette)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    colors = ["#0072B2", "#E69F00", "#D55E00", "#CC79A7"]

    # Figure 1: 3-panel summary (Components, Model Comparison, Severity Moderation)
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.1), dpi=300)
    comps = ["added_emotional_claims", "added_intensifiers_absolutes", "added_blame_accusations", "added_fabricated_facts"]
    comp_labels = ["Emotional claims", "Intensifiers/absolutes", "Added blame", "Fabricated facts"]
    comp_colors = ["#0072B2", "#E69F00", "#D55E00", "#009E73"]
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
    axes[0].set_title("A. Added Distortion Components")
    axes[0].legend(frameon=False, fontsize=8, loc="upper left")

    # Panel B: Total added distortion by Model x Condition (95% bootstrap CI)
    mod_colors = ["#0072B2", "#009E73", "#CC79A7", "#E69F00"]
    mod_markers = ["o", "^", "D", "v"]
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
        short_m = m.replace("models/", "").replace("-preview", "")
        axes[1].errorbar(
            x + offset,
            ys,
            yerr=err_arr,
            marker=mod_markers[idx % len(mod_markers)],
            capsize=3.5,
            linewidth=1.8,
            label=short_m,
            color=mod_colors[idx % len(mod_colors)],
        )
    axes[1].axhline(0, linestyle="--", color="gray", linewidth=0.9)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[1].set_ylabel("Total Added Distortion (95% CI)")
    axes[1].set_title("B. Model Comparison Across Conditions")
    axes[1].legend(frameon=False, fontsize=8, loc="upper left")

    # Panel C: Delta emotional intensity (1-7 scale) by Severity x Condition (95% CI)
    sev_styles = [("mild", "Mild Drafts (n=30)", "#0072B2", "o"), ("moderate", "Moderate Drafts (n=30)", "#D55E00", "s")]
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
        axes[2].errorbar(
            x + offset,
            ys,
            yerr=err_arr,
            marker=mk,
            capsize=3.5,
            linewidth=1.8,
            label=lbl,
            color=col,
        )
    axes[2].axhline(0, linestyle="--", color="gray", linewidth=0.9)
    axes[2].set_xticks(x)
    axes[2].set_xticklabels([COND_LABELS[c] for c in COND_ORDER], rotation=14)
    axes[2].set_ylabel("Change in Intensity Score (1-7 Scale)")
    axes[2].set_title("C. Intensity Shift by Draft Severity (95% CI)")
    axes[2].legend(frameon=False, fontsize=8, loc="upper left")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig1_study1_distortion_by_condition.png", dpi=300)
    plt.savefig(FIG_DIR / "fig1_study1_distortion_by_condition.pdf")
    plt.close(fig)

    # Exploratory H1b checks: any added distortion proportions & Polish > 0
    exp_lines = ["## Exploratory H1b Proportions & Severity Breakdown"]
    for cond in COND_ORDER:
        sub = ok_df[ok_df["condition"] == cond]
        rate = sub["any_added_distortion"].mean() * 100.0
        exp_lines.append(f"- `{cond}`: {sub['any_added_distortion'].sum()}/{len(sub)} ({rate:.1f}%) outputs had >=1 added distortion item.")
    sev_tab = ok_df.groupby(["severity", "condition"], observed=False)[["total_added_distortion", "added_emotional_claims", "delta_intensity_est", "length_ratio"]].mean().round(3).reset_index()
    exp_lines.append("")
    exp_lines.append(sev_tab.to_markdown(index=False) if hasattr(sev_tab, "to_markdown") else sev_tab.to_string(index=False))

    # Write plain-language stats report
    lines = [
        "# Study 1 Statistical Report (`study1_stats_report.md`)",
        "",
        f"- **Dataset (untruncated `STOP` outputs):** {len(ok_df)} complete outputs out of {total_rows} logged cells across {len(models)} complete model (`{', '.join(models)}`) and 60 fictional drafts.",
        "- **Scoring caveat:** Metrics below use the deterministic lexical/claim diff automated pre-screen (`study1/code/score_study1.py`); two-human-coder $\\kappa$ validation remains required before final journal claims.",
        "",
        "## Condition Descriptives (Automated Pre-Screen)",
        desc_df.to_markdown(index=False) if hasattr(desc_df, "to_markdown") else desc_df.to_string(index=False),
        "",
        "## Model x Condition Means",
        cm_tab.to_markdown(index=False) if hasattr(cm_tab, "to_markdown") else cm_tab.to_string(index=False),
        "",
        "## Paired Contrasts (Pre-Specified H1 & Exploratory H1b)",
        all_contrasts.to_markdown(index=False) if hasattr(all_contrasts, "to_markdown") else all_contrasts.to_string(index=False),
        "",
        *exp_lines,
        "",
        "## Mixed-Effects Models (`MixedLM` with Stimulus Random Intercepts)",
    ]
    for outcome, summ in mixed_summaries:
        lines.extend([f"### Outcome: `{outcome}`", "```", summ, "```", ""])

    REPORT_MD.write_text("\n".join(lines), encoding="utf-8")
    print("Study 1 analysis complete. Outputs saved to analysis/tables, analysis/figures, analysis/study1_stats_report.md")


if __name__ == "__main__":
    main()
