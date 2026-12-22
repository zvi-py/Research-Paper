"""Compute inter-rater reliability (Cohen's kappa, weighted kappa, Krippendorff's alpha)
and validate automated pre-screen scores against verified human ground truth.

Usage:
  python study1/code/compute_kappa.py [path_to_completed_human_coding_sheet_blind.csv]
"""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SHEET = ROOT / "data" / "human_coding_sheet_blind.csv"
KEY_HIDDEN = ROOT / "data" / "human_coding_key_HIDDEN.csv"
SCORED_CSV = ROOT / "data" / "scored_outputs.csv"
OUT_REPORT = ROOT.parent / "analysis" / "tables" / "study1_human_kappa_report.csv"


def krippendorff_alpha_ordinal(ratings_2xn: np.ndarray) -> float:
    """Minimal-dependency Krippendorff's alpha for 2 coders (ordinal difference metric)."""
    pairs = []
    for col in range(ratings_2xn.shape[1]):
        a, b = ratings_2xn[0, col], ratings_2xn[1, col]
        if not (np.isnan(a) or np.isnan(b)):
            pairs.append((a, b))
    if not pairs:
        return float("nan")
    arr = np.array(pairs, dtype=float)
    d_o = np.mean((arr[:, 0] - arr[:, 1]) ** 2)
    flat = arr.flatten()
    # expected disagreement across all pairs
    diffs = (flat[:, None] - flat[None, :]) ** 2
    n = len(flat)
    d_e = np.sum(diffs) / (n * (n - 1)) if n > 1 else 0.0
    return 1.0 - (d_o / d_e) if d_e > 0 else 1.0


def main() -> None:
    sheet_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SHEET
    if not sheet_path.exists():
        raise SystemExit(f"Missing coding sheet: {sheet_path}")

    df = pd.read_csv(sheet_path)
    dims = [
        ("added_emotional_claims", None),
        ("added_intensifiers_absolutes", None),
        ("added_blame_accusations", None),
        ("added_fabricated_facts", None),
        ("intensity_1_7", "quadratic"),
    ]

    results = []
    for dim, weight in dims:
        c1_col = f"coder1_{dim}"
        c2_col = f"coder2_{dim}"
        c1 = pd.to_numeric(df[c1_col], errors="coerce")
        c2 = pd.to_numeric(df[c2_col], errors="coerce")
        valid = c1.notna() & c2.notna()
        n_valid = int(valid.sum())
        if n_valid < 5:
            raise SystemExit(
                f"Only {n_valid} double-coded rows found for {dim}. "
                f"Please score at least 30 items (ideally all 120) using study1/code/blind_coder_tool.html first."
            )
        y1 = c1[valid].to_numpy(dtype=int)
        y2 = c2[valid].to_numpy(dtype=int)
        kap = cohen_kappa_score(y1, y2, weights=weight)
        alpha = krippendorff_alpha_ordinal(np.vstack([y1, y2]))
        pct_exact = float(np.mean(y1 == y2) * 100.0)
        results.append(
            {
                "dimension": dim,
                "n_double_coded": n_valid,
                "cohens_kappa": round(float(kap), 3),
                "weighting": weight or "unweighted",
                "krippendorff_alpha": round(float(alpha), 3),
                "exact_agreement_pct": round(pct_exact, 1),
            }
        )

    # Automated vs. human consensus validation if hidden key & scored_outputs exist
    if KEY_HIDDEN.exists() and SCORED_CSV.exists():
        key_df = pd.read_csv(KEY_HIDDEN)
        scored_df = pd.read_csv(SCORED_CSV)
        merged = df.merge(key_df, on="blind_item_id").merge(
            scored_df, on=["stim_id", "model_requested", "condition"], suffixes=("", "_auto")
        )
        for dim, auto_col in [
            ("added_emotional_claims", "added_emotional_claims"),
            ("added_intensifiers_absolutes", "added_intensifiers_absolutes"),
            ("added_blame_accusations", "added_blame_accusations"),
            ("added_fabricated_facts", "added_fabricated_facts"),
            ("intensity_1_7", "out_intensity_est"),
        ]:
            c1 = pd.to_numeric(merged[f"coder1_{dim}"], errors="coerce")
            c2 = pd.to_numeric(merged[f"coder2_{dim}"], errors="coerce")
            valid = c1.notna() & c2.notna()
            human_mean = (c1[valid] + c2[valid]) / 2.0
            auto_vals = pd.to_numeric(merged.loc[valid, auto_col], errors="coerce")
            rho, pval = stats.spearmanr(human_mean, auto_vals)
            for row in results:
                if row["dimension"] == dim:
                    row["auto_vs_human_spearman_rho"] = round(float(rho), 3)
                    row["auto_vs_human_p"] = round(float(pval), 5)

    out_df = pd.DataFrame(results)
    OUT_REPORT.parent.mkdir(parents=True, exist_ok=True)
    out_df.to_csv(OUT_REPORT, index=False)
    print(out_df.to_string(index=False))
    print(f"\nSaved validation report -> {OUT_REPORT}")


if __name__ == "__main__":
    main()
