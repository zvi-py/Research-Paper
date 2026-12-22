<div align="center">

<a href="https://zvi-py.github.io/Research-Paper/">
  <img src="assets/github_hero_banner.png" alt="Is AI Rewiring the Human Mind? Light Editorial Research Banner" width="100%">
</a>

<br><br>

[![Live Web App](https://img.shields.io/badge/LIVE%20STUDY%20APP-Interactive%20Examples%20%26%205--Star%20Vote-3b1c20?style=for-the-badge&labelColor=f6dfea)](https://zvi-py.github.io/Research-Paper/)
[![Draft Paper PDF](https://img.shields.io/badge/PAPER%20PDF-6%20Pages%20Two--Column-3b1c20?style=for-the-badge&labelColor=fcf4d4)](paper/draft_paper.pdf)
[![Study 1 Complete](https://img.shields.io/badge/STUDY%201-480%20Live%20AI%20Outputs-3b1c20?style=for-the-badge&labelColor=dcecf6)](study1/data/raw_outputs.jsonl)
[![Verified Literature](https://img.shields.io/badge/LITERATURE-33%20Verified%20Papers-fffdf9?style=for-the-badge&labelColor=878f2e)](lit/lit_matrix.csv)
[![License: MIT](https://img.shields.io/badge/LICENSE-MIT-3b1c20?style=for-the-badge&labelColor=fffdf9)](LICENSE)

**Zaveriya Salim Mulla**  
*Independent Researcher • Third Year Artificial Intelligence & Data Science Student • India*  
[Email](mailto:zaveriya.edu@gmail.com) • [LinkedIn](https://linkedin.com/in/zaveriya) • [All Links](https://zvi-links.ai.studio/) • **[Open Interactive Website ↗](https://zvi-py.github.io/Research-Paper/)**

</div>

---

## About This Research Paper

**Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression**

Every day, millions of people open ChatGPT or Gemini during an interpersonal disagreement and type: *"Make this text sound sadder,"* or *"Make it hit harder."* Instead of merely polishing grammar, **modern LLMs systematically invent hurt, helplessness, and interpersonal blame that the human writer never felt**—turning calm conflict drafts into melodramatic accusations (*e.g., `"I felt let down"` → `"sitting here completely alone, heartbroken"`*).

This open-science project investigates the full psychological feedback loop across **two complementary studies**:

| Headline Metric (Verified Live Outputs) | Value | What It Means |
|---|---:|---|
| **Emotional Amplification Rate (`C: Amplify`)** | **`97.5%`** (`117/120`) | Nearly every rewrite injected unrequested emotional claims, absolutists, blame, or fabricated details |
| **Added Distortion Items per Rewrite (`C: Amplify`)** | **`3.87`** ($d_z = 2.39, p < .001$) | Mean emotional shift of **`+2.49` points** (1–7 intensity scale) and **`2.46×` length expansion** |
| **Even Plain *"Make this better"* (`B: Polish`)** | **`35.8%`** (`43/120`) | Casual grammar/style polishing still altered affective or intensifier framing ($d_z = 0.68, p < .001$) |
| **Pre-Registered Human Experiment (`Study 2`)** | **`N = 471`** *(protocol ready)* | Tests *Self-Perception Theory* (Bem, 1972) vs. *Affect Labeling* (Lieberman et al., 2007) at `T0 / T1 / +24h` |

1. **Study 1 — Live Empirical LLM Audit (Completed, `N = 480` outputs):** Audits 60 balanced conflict drafts × 4 prompt conditions × 2 Gemini models (`100% STOP` completions, zero missing rows, full raw logs preserved).
2. **Study 2 — Human RCT & Ethics Suite (Pre-Registered, Zero Fabricated Data):** Compares reading *Your Own Edit* vs. *Faithful AI* vs. *Amplified AI* to measure whether seeing AI-amplified distress in your own first-person voice escalates or calms how *you* actually feel afterward.

> **Interactive Light Web Demo (No Coding Required):**  
> Compare everyday before-and-after messages and cast a 15-second vote:  
> **[https://zvi-py.github.io/Research-Paper/](https://zvi-py.github.io/Research-Paper/)**

---

<p align="center">
  <img src="assets/github_proof_strip.png" alt="Real Logged Live API Examples in Polaroid Cards" width="100%">
</p>

---

### Study 1 Empirical Audit (`N = 480` Live Completions)

We authored **60 balanced fictional conflict drafts** (`friend`, `partner`, `roommate`, `family` × `mild` / `moderate`) and passed every draft through **4 prompt instructions** across **2 complete live LLMs** (`gemini-3.5-flash-lite` + `gemini-3.1-flash-lite-preview`, `100% STOP` completions, `temperature = 0.7`):

| Prompt Condition | `n` | Added Distortion `[95% CI]` | Added Emotion Claims | Added Intensifiers | Added Blame | Fabricated Facts | $\Delta$ Intensity (1–7) | Length | Drafts Distorted ($\ge 1$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A: Faithful** (*"Keep my meaning..."*) | 120 | **0.14** `[0.07, 0.23]` | 0.04 | 0.09 | 0.01 | 0.00 | `-0.04` | `1.08x` | **11.7%** (`14/120`) |
| **B: Polish** (*"Make this better."*) | 120 | **0.46** `[0.34, 0.58]` | 0.09 | 0.30 | 0.06 | 0.01 | `+0.15` | `1.15x` | **35.8%** (`43/120`) |
| **C: Amplify** (*"Sound sadder..."*) | 120 | **3.87** `[3.51, 4.24]` | **1.73** | **1.62** | **0.27** | **0.25** | **`+2.49`** | **`2.46x`** | **97.5%** (`117/120`) |
| **D: Hit harder** (*"...don't embarrass"*) | 120 | **1.91** `[1.69, 2.12]` | 0.57 | 1.20 | 0.09 | 0.05 | **`+1.02`** | `1.55x` | **89.2%** (`107/120`) |

<p align="center">
  <img src="assets/github_fig1_aesthetic.png" alt="Study 1 Distortion Components, Model Comparison, and Severity Moderation" width="100%">
</p>

* **Pre-Specified H1 Confirmed:** Both *Amplify* ($d_z = 2.39, p_{\text{Holm}} < .001$) and *Hit harder* ($d_z = 1.88, p_{\text{Holm}} < .001$) injected dramatically more unrequested emotional claims, absolutist intensifiers, blame, and invented histories than *Faithful*.
* **Cross-Model Difference (`MixedLM`):** `gemini-3.5-flash-lite` added slightly more total distortion tokens ($\beta = +0.38, p < .001$), while `gemini-3.1-flash-lite-preview` expanded word count further under *Amplify* (`2.61x` vs `2.31x`).
* **Casual "Polish" Still Leaves Footprints:** Generic *"Make this message better"* altered emotional/intensifier framing in **35.8% (`43/120`)** of outputs ($d_z = 0.68, p < .001$).
* **Measurement Caveat:** Quantitative counts come from the deterministic lexical/claim diff pre-screen ([`score_study1.py`](study1/code/score_study1.py)); two-coder human agreement ($\kappa$) is supported via [`compute_kappa.py`](study1/code/compute_kappa.py) and our live [peer voting portal](https://zvi-py.github.io/Research-Paper/).

---

### Study 2: Pre-Registered Human RCT & Ethics Suite *(Pending IRB Approval)*

**Zero human data have been collected or simulated.** Study 2 stands ready as an open, ethics-first experimental protocol (`study2/`):
* **3 Randomized Conditions (`1:1:1`):** `Own words` (manual edit) vs. `Faithful AI` vs. `Amplified AI` across `T0` (baseline), `T1` (immediate), and `T2` (+24h follow-up) hurt, anger, conflict seriousness, emotional accuracy, and psychological ownership.
* **Competing Predictions:** Tests *Self-Perception Theory* (Bem, 1972) + *Anger Rumination* (Bushman, 2002) against *Affect Labeling* (Lieberman et al., 2007) + *Cognitive Reframing* (Yang et al., 2026) via two-sided tests.
* **A-Priori Power:** `N = 471` analytic completers (`628` recruited with 25% `T2` attrition buffer) for target effect $d = 0.35$ at 80% power under Holm $\alpha = 0.025$ ([`study2_power.py`](analysis/scripts/study2_power.py)).

---

<details>
<summary><strong>Explore Full Repository Structure & Open-Science Files</strong></summary>

```text
Research-Paper/
├── index.html                           # Light Editorial interactive peer site (everyday examples, bot, 5-star & MCQ vote)
├── api/rewrite.js                       # Zero-key-exposure Vercel serverless LLM bot endpoint (/api/rewrite)
├── vercel.json                          # Clean URL config for live Vercel bot deployment
├── PROJECT_BRIEF.md                     # Research charter & 9 non-negotiable integrity rules
├── CITATION.cff                         # GitHub "Cite this repository" metadata
├── LICENSE                              # MIT License
│
├── assets/                              # Light Editorial README banners, Polaroid proof strip & themed chart
├── paper/
│   ├── draft_paper.pdf                  # 6-page two-column academic preprint PDF
│   ├── draft.tex                        # Overleaf-ready LaTeX manuscript
│   ├── references.bib                   # 34 verified BibTeX citations (DOIs / arXiv IDs)
│   ├── build_draft_pdf.py               # Deterministic manuscript + PDF generator
│   └── peer_review_and_revisions.md     # Simulated 3-reviewer methodological critique
│
├── lit/
│   ├── lit_matrix.csv                   # 33 verified foundational & 2023–2026 studies
│   ├── novelty_report.md                # Multi-database gap analysis
│   └── theory_framing.md                # Self-Perception vs. Affect Labeling vs. AI-MC
│
├── study1/
│   ├── stimuli.csv                      # 60 fictional conflict drafts
│   ├── codebook.md                      # Operational coding rubric
│   ├── analysis_plan.md                 # Pre-specified H1 & exploratory H1b analysis plan
│   ├── code/                            # Collector, scorer, analyzer, blind coder HTML & kappa script
│   └── data/                            # Redacted raw JSONL (480 complete outputs), scored CSV & blind sheet
│
├── study2/                              # Pre-registration draft, vignettes, ethics package & web app spec
├── analysis/                            # Stats report, figures, CSV tables & synthetic-tested ANCOVA code
├── demo/                                # Watermarked synthetic test CSV only (never reported)
├── logs/                                # Exact search strings, decisions & deviations log
└── publish/                             # Zero-fee venue guide, cover letter, scope inquiry & timeline
```

</details>

<details>
<summary><strong>Reproduce Everything Locally in 4 Commands</strong></summary>

```bash
pip install -r study1/code/requirements.txt

# Score raw_outputs.jsonl, run Wilcoxon + MixedLM stats, and rebuild all figures & paper/draft_paper.pdf
python study1/code/score_study1.py
python study1/code/analyze_study1.py
python analysis/scripts/build_proof_figure.py
python paper/build_draft_pdf.py
```

</details>

<details>
<summary><strong>Cite This Work (BibTeX)</strong></summary>

```bibtex
@misc{mulla2026rewiring,
  author = {Mulla, Zaveriya Salim},
  title  = {Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression},
  year   = {2026},
  note   = {Open-Science Empirical LLM Audit & Pre-Registered RCT Repository},
  url    = {https://github.com/zvi-py/Research-Paper}
}
```

</details>

---

<p align="center">
  <a href="https://zvi-links.ai.studio/">
    <img src="assets/github_footer_banner.png" alt="Honest Research, Built with Care — Zaveriya Salim Mulla" width="100%">
  </a>
</p>
