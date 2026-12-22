"""A-priori power analysis for Study 2 (3-arm online randomized experiment).

Computes required sample sizes across plausible effect sizes (Cohen's d and f)
without fabricating any empirical effect size. Saves Markdown/CSV table to
../tables/study2_power_table.csv.
"""

from __future__ import annotations

import math
from pathlib import Path
import pandas as pd
from statsmodels.stats.power import FTestAnovaPower, TTestIndPower

OUT_CSV = Path(__file__).resolve().parent.parent / "tables" / "study2_power_table.csv"


def main() -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    ttest = TTestIndPower()
    anova = FTestAnovaPower()

    rows = []
    # Pairwise planned comparison: Amplified AI vs Faithful AI (and vs Own words)
    # Using two-sided alpha=0.05 and Holm-adjusted alpha=0.025 sensitivity
    for d in [0.25, 0.30, 0.35, 0.40, 0.50]:
        f_equiv = round(d / 2.0, 3)  # approximate omnibus f when 2 arms differ by d
        for power in [0.80, 0.90]:
            n_per_arm_unadj = math.ceil(
                ttest.solve_power(effect_size=d, alpha=0.05, power=power, alternative="two-sided")
            )
            n_per_arm_holm = math.ceil(
                ttest.solve_power(effect_size=d, alpha=0.025, power=power, alternative="two-sided")
            )
            n_total_omnibus = math.ceil(
                anova.solve_power(effect_size=f_equiv, k_groups=3, alpha=0.05, power=power)
            )
            # Total N across 3 equal arms, plus 25% attrition buffer for 24h follow-up (T2)
            n_total_holm = 3 * n_per_arm_holm
            n_recruit_25pct_buf = math.ceil(n_total_holm / 0.75)
            rows.append(
                {
                    "pairwise_d": d,
                    "approx_omnibus_f": f_equiv,
                    "target_power": power,
                    "n_per_arm_alpha05": n_per_arm_unadj,
                    "n_per_arm_holm025": n_per_arm_holm,
                    "total_n_3arm_holm025": n_total_holm,
                    "total_n_omnibus_f": n_total_omnibus,
                    "recruit_n_with_25pct_T2_attrition": n_recruit_25pct_buf,
                }
            )

    df = pd.DataFrame(rows)
    df.to_csv(OUT_CSV, index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
