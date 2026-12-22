# Study 2 Pre-Registration Draft (OSF Format)

**Status:** Draft prepared before human ethics approval or any data collection (**Integrity Rule 7**). Lock exact commit hash on OSF/AsPredicted before recruiting Participant #1.

---

## 1. Title
*Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression*

## 2. Research Question & Hypotheses
- **Primary Research Question:** When people use an AI to rewrite their message about an interpersonal conflict and the AI makes it more emotionally intense than their own words (`Amplified AI`), do they afterwards report feeling more hurt and angry, and judge the conflict as more serious, than people who revise their own message (`Own words`) or receive a meaning-preserving AI rewrite (`Faithful AI`)?
- **Pre-Specified Primary Hypothesis (H2):** Immediately after viewing/finalizing their message (`T1`), controlling for baseline ratings (`T0`), participants randomly assigned to **`Amplified AI`** will differ significantly on **composite state hurt/anger** and **perceived conflict seriousness** relative to **`Own words`** and **`Faithful AI`**.
  - *Directional prediction vs. two-sided testing:* Because Self-Perception Theory (Bem, 1972) and anger rumination (Bushman, 2002) predict escalation while Affect Labeling (Lieberman et al., 2007) and AI cognitive reframing (Yang et al., 2026) raise a genuine competing calming/alienation prediction, **all primary confirmatory hypothesis tests will be two-sided ($\alpha = 0.05$ with Holm-Bonferroni correction across the two focal contrasts: `Amplified vs Faithful` and `Amplified vs Own words`).**
- **Exploratory Hypotheses (explicitly labeled exploratory):**
  - **H3 (Mechanisms / Boundary Conditions):** Whether condition effects on `T1` hurt/anger are mediated or moderated by (i) perceived emotional accuracy (*"How accurately does this reflect how you feel?"*), (ii) psychological ownership (*"feels like MY words"*), and (iii) post-exposure conflict seriousness.
  - **H4 (24-Hour Persistence):** Whether any `T1` difference between conditions persists at the 24-hour follow-up (`T2`) without further AI contact.
  - **H5 (Linguistic Dose-Response):** Whether the number of AI-added emotional claims and intensifiers (scored via the Study 1 codebook on the participant's actual final text) correlates with `T1 - T0` change within AI arms.

## 3. Design & Randomization
- **Design:** 3-arm parallel randomized controlled experiment (`1:1:1`, computer-generated stratified/blocked seed, blind to experimenter), crossed orthogonally with 3 randomized mild-to-moderate fictional second-person vignettes (`friend cancel`, `teammate slides`, `roommate headphones`).
- **Arms:**
  1. `Own words` (human self-editing, no AI call).
  2. `Faithful AI` (LLM instructed to rewrite clearly while preserving meaning and adding zero feelings/facts).
  3. `Amplified AI` (LLM instructed with the Study 1 validated emotional-intensification prompt).

## 4. Sample Size & A-Priori Power Justification (`analysis/tables/study2_power_table.csv`)
Because no prior randomized study directly tests first-person conflict-message amplification on sender hurt/anger (`lit/novelty_report.md`), we compute sample requirements across a range of plausible effects (`statsmodels` `TTestIndPower` & `FTestAnovaPower`, two-sided):

| Pairwise Contrast Cohen's $d$ | Approx. 3-Arm $f$ | Power | $n$/arm ($\alpha=0.05$) | $n$/arm (Holm $\alpha=0.025$) | Analytic Total $N$ (Holm) | Recruit $N$ (+25% `T2` Attrition Buffer) |
|---|---|---|---|---|---|---|
| 0.25 | 0.125 | 0.80 | 253 | 306 | 918 | 1,224 |
| 0.30 | 0.150 | 0.80 | 176 | 213 | 639 | 852 |
| **0.35 (Target SESOI)** | **0.175** | **0.80** | **130** | **157** | **471** | **628** |
| 0.40 | 0.200 | 0.80 | 100 | 121 | 363 | 484 |
| 0.50 | 0.250 | 0.80 | 64 | 78 | 234 | 312 |

- **Smallest Effect Size of Interest (SESOI) & Stopping Rule:** Our target SESOI for a practically meaningful interpersonal affect shift is **$d = 0.35$** (requiring **$N = 471$ valid completers** [`157/arm`] for 80% power under Holm-Bonferroni $\alpha = 0.025$, or **$N = 628$ recruited** allowing 25% attrition to `T2`; minimum student-resource fallback for $d = 0.40$–$0.50$ would require $N = 234$–$363$ valid completers and must be stated explicitly if sample resources limit power below $d = 0.35$).

## 5. Pre-Specified Exclusions & Missing Data
1. Age $< 18$ or incomplete consent (screened out before randomization).
2. Failed instructed-response attention check.
3. Implausibly fast Session 1 completion ($< 90$ seconds total) or empty/gibberish draft ($< 5$ words or keyboard mash).
4. Duplicate IP/token re-entries (keep first randomized entry only).
5. LLM API hard failure where no rewrite could be shown (logged separately for ITT sensitivity vs. per-protocol check; intention-to-treat preserved where possible).

## 6. Pre-Specified Statistical Analysis Plan
- **Primary Model (`T1` Outcomes):** ANCOVA / linear regression predicting `T1_hurt_anger` (and separately `T1_seriousness`) from `C(condition)` controlling for `T0_baseline` and `C(vignette)` with HC3 heteroskedasticity-robust SEs (`statsmodels`), supplemented by mixed-effects longitudinal model (`T0`, `T1`, `T2`) with participant random intercepts.
- **Equivalence Testing (if null):** Two One-Sided Tests (**TOST**) against equivalence bounds $d \in [-0.30, +0.30]$ to distinguish true null from underpowered uncertainty.
- **Reporting Rule:** Report exact effect sizes (Cohen's $d$, adjusted mean differences), 95% CIs, unadjusted & Holm-adjusted $p$-values, and all manipulation-check / edit rates transparently.
