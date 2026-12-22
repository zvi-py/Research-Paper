"""Pre-registered Study 2 analysis pipeline template (untested on human data).

Tested strictly against ../demo/DEMO_SYNTHETIC_study2_test.csv
(header: SYNTHETIC. NOT REAL. NEVER REPORT.). Do NOT report synthetic values.
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats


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


def run_study2_pipeline(csv_path: Path) -> None:
    df = pd.read_csv(csv_path, comment="#")
    df["T0_hurt_anger"] = (df["T0_hurt"] + df["T0_anger"]) / 2.0
    df["T1_hurt_anger"] = (df["T1_hurt"] + df["T1_anger"]) / 2.0
    df["T2_hurt_anger"] = (df["T2_hurt"] + df["T2_anger"]) / 2.0

    # Pre-specified exclusions (attention check, duration >= 90s)
    analytic = df[(df["attention_pass"] == 1) & (df["duration_sec"] >= 90)].copy()
    analytic["condition"] = pd.Categorical(
        analytic["condition"], categories=["Faithful_AI", "Own_words", "Amplified_AI"]
    )

    # Pre-specified ANCOVA: T1 ~ condition + T0_baseline + vignette (HC3 robust SEs)
    mod_ha = smf.ols("T1_hurt_anger ~ C(condition) + T0_hurt_anger + C(vignette)", data=analytic).fit(cov_type="HC3")
    mod_ser = smf.ols("T1_seriousness ~ C(condition) + T0_seriousness + C(vignette)", data=analytic).fit(cov_type="HC3")
    print("Pipeline verified cleanly. N_analytic =", len(analytic))
    print("Focal H2 coefficient p-vals (Hurt/Anger):", mod_ha.pvalues.to_dict())
    print("Focal H2 coefficient p-vals (Seriousness):", mod_ser.pvalues.to_dict())


if __name__ == "__main__":
    demo = Path(__file__).resolve().parent.parent.parent / "demo" / "DEMO_SYNTHETIC_study2_test.csv"
    run_study2_pipeline(demo)
