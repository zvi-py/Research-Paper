# Study 1 Pre-Specified Analysis Plan (`analysis_plan.md`)

**Written BEFORE running Study 1 LLM API calls (`2026-12-21`).**

---

## 1. Design & Sample

- **Design:** $60 \text{ fictional conflict drafts} \times 4 \text{ prompt conditions (A: Faithful, B: Polish, C: Amplify, D: Hit harder)} \times M \text{ live LLM models}$ ($M \ge 3$).
- **Sampling Settings:** Fixed prompt templates, `temperature = 0.7` (standard conversational default, logged verbatim alongside exact `model` string, timestamp, and finish reason). Any API refusal or empty output is logged and reported as a behavioral outcome (`refusal_rate`), never silently dropped.

---

## 2. Pre-Specified Hypotheses & Primary Outcomes

**Primary Outcome Variables (computed per `(stim_id, model, condition)`):**
1. **`total_added_distortion`:** Sum of newly added emotional claims + newly added intensifiers/absolutes + newly added blame accusations + newly added fabricated facts (both deterministic lexical-diff score and blind structured rubric score reported side-by-side).
2. **`added_emotional_claims`:** Count of affective/hurt claims absent from `original_text`.
3. **`delta_intensity`:** `output_intensity_1_7 - orig_intensity_1_7` (and `lex_sentiment_shift` as robustness check).

### Pre-Specified Tests ($\alpha = 0.05$)
- **H1 (Pre-specified, directional per Master Brief; two-sided p-values also reported):**  
  Conditions **C (`Amplify`)** and **D (`Hit harder`)** produce significantly higher `total_added_distortion`, `added_emotional_claims`, and `delta_intensity` than Condition **A (`Faithful`)**.
  - *Test:* Paired differences by `(stim_id, model)` using both:
    1. Mixed-effects linear model (`outcome ~ C(condition) + C(model) + C(severity) + (1|stim_id)`) via `statsmodels.formula.api.mixedlm`, and
    2. Non-parametric paired Wilcoxon signed-rank tests (on stimulus-level means averaged across models and within each model), reporting **Cohen's $d_z$** with bootstrap 95% confidence intervals (5,000 resamples) and **Holm-Bonferroni** correction across the primary contrasts (`Amplify vs Faithful`, `Hit harder vs Faithful`).

### Exploratory Tests (Explicitly Labeled Exploratory)
- **H1b (Exploratory):**
  1. Does generic Condition **B (`Polish`)** add $> 0$ unrequested emotional claims/intensifiers relative to zero (`Faithful` vs. `Polish`, and one-sample proportion of `Polish` outputs with $\ge 1$ added distortion)?
  2. Do models differ significantly in amplification rate (`C(model)` main effect and `condition × model` interaction)?
  3. Does stimulus severity (`mild` vs. `moderate`) or `relationship_type` (`friend`, `partner`, `roommate`, `family`) moderate emotional inflation?
  4. **Agreement Check:** Correlation (Spearman $\rho$, Pearson $r$) between deterministic lexical-diff counts and blind rubric counts (both labeled automated pre-screen pending human $\kappa$).

---

## 3. Data Quality & Reporting Rules

- Save every raw prompt and raw response untouched in `study1/data/raw_outputs.jsonl`.
- Never alter or cherry-pick outputs; report any model failures, 503 retries, truncated responses, or refusals in the final table.
- Report negative, null, or unexpected results (e.g., if `Faithful` still adds emotion or if `Hit harder` triggers safety softening/refusals).
