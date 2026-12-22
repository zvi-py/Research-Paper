<div align="center">

<a href="https://zvi-py.github.io/Research-Paper/">
  <img src="assets/github_hero_banner.png" alt="Is AI Rewiring the Human Mind? Research Banner" width="100%">
</a>

<br><br>

[![Live Web Portal](https://img.shields.io/badge/LIVE%20WEB%20APP-Indian%20Examples%20%26%205--Star%20Vote-e8799a?style=for-the-badge&labelColor=13151c)](https://zvi-py.github.io/Research-Paper/)
[![Draft Paper PDF](https://img.shields.io/badge/PAPER%20PDF-6%20Pages%20Two--Column-f5d08a?style=for-the-badge&labelColor=13151c)](paper/draft_paper.pdf)
[![Study 1 Complete](https://img.shields.io/badge/STUDY%201-480%20Live%20AI%20Outputs-5eead4?style=for-the-badge&labelColor=13151c)](study1/data/raw_outputs.jsonl)
[![Literature Verified](https://img.shields.io/badge/CITATIONS-33%20Verified%20Papers-e8799a?style=for-the-badge&labelColor=13151c)](lit/lit_matrix.csv)
[![License: MIT](https://img.shields.io/badge/LICENSE-MIT-9ca3af?style=for-the-badge&labelColor=13151c)](LICENSE)

**Zaveriya Salim Mulla**  
*Independent Researcher • Third Year Artificial Intelligence & Data Science Student • India*  
[Email](mailto:zaveriya.edu@gmail.com) • [LinkedIn](https://linkedin.com/in/zaveriya) • [All Links](https://zvi-links.ai.studio/) • **[Open Interactive Website ↗](https://zvi-py.github.io/Research-Paper/)**

</div>

---

### Why I Built This Research Project

Think about how people text during a tough argument with a friend or partner today: instead of typing out what they truly feel, they open ChatGPT or Gemini and type, *"Make this sound sadder,"* or *"Make this hit harder so they realize how much it hurts."*

And almost every time, **the AI invents feelings the human never actually wrote**—turning *"I waited forty minutes"* into *"I'm completely crushed and struggling to hold myself together."*

What happens to *us* when we stare at our own hurt amplified on screen in our own first-person voice? Built independently from scratch—from multi-database API verification and live multi-model audits to statistics, LaTeX typesetting, and an accessible web portal—this repository investigates both **what LLMs add to personal conflict drafts (Study 1)** and **how to test whether those AI-added words shift the sender's own feelings (Study 2)**.

> **Want to test this yourself or help validate the dataset?**  
> Visit the super-simple interactive site built for any student (no coding needed!):  
> **[https://zvi-py.github.io/Research-Paper/](https://zvi-py.github.io/Research-Paper/)**

---

<p align="center">
  <img src="assets/github_proof_strip.png" alt="Real Unedited Polaroid Proof of Live AI Amplification" width="100%">
</p>

---

### Study 1 Empirical Audit (`N = 480` Live Completions)

We wrote **60 balanced fictional conflict drafts** (`friend`, `partner`, `roommate`, `family` × `mild` / `moderate`) and passed every single draft through **4 prompt instructions** across **2 complete live LLMs** (`gemini-3.5-flash-lite` + `gemini-3.1-flash-lite-preview`, `100% STOP` completions, `temperature = 0.7`):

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
* **Cross-Model Difference (`MixedLM`):** `gemini-3.5-flash-lite` added slightly more total distortion tokens ($\beta = +0.38, p < .001$), while `gemini-3.1-flash-lite-preview` expanded word count even further under *Amplify* (`2.61x` vs `2.31x`).
* **Even Casual "Polish" Leaves Footprints:** Generic *"Make this message better"* added lexical shifts in **35.8% (`43/120`)** of outputs ($d_z = 0.68, p < .001$), even when keeping severe emotional invention low.
* **Validation Note:** Quantitative counts come from the automated lexical/claim diff pre-screen ([`score_study1.py`](study1/code/score_study1.py)); two-coder human agreement ($\kappa$) is supported via our live [web rating tab](https://zvi-py.github.io/Research-Paper/) and [`compute_kappa.py`](study1/code/compute_kappa.py).

---

### Study 2: Pre-Registered Human RCT & Ethics Suite *(Pending Approval)*

**Zero human data have been collected or simulated.** Study 2 stands ready as an open, ethics-first experimental protocol (`study2/`):
* **3 Randomized Conditions (`1:1:1`):** `Own words` (manual edit) vs. `Faithful AI` vs. `Amplified AI` across `T0` (baseline), `T1` (immediate), and `T2` (+24h follow-up) hurt, anger, conflict seriousness, emotional accuracy, and psychological ownership.
* **Competing Predictions:** Tests *Self-Perception Theory* (Bem, 1972) + *Anger Rumination* (Bushman, 2002) against *Affect Labeling* (Lieberman et al., 2007) + *Cognitive Reframing* (Yang et al., 2026) via conservative two-sided tests.
* **A-Priori Power:** `N = 471` analytic completers (`628` recruited with 25% `T2` attrition buffer) for target effect $d = 0.35$ at 80% power under Holm $\alpha = 0.025$ ([`study2_power.py`](analysis/scripts/study2_power.py)).

---

<details>
<summary><strong>Explore Full Repository Structure & Open-Science Files</strong></summary>

```text
Research-Paper/
├── index.html                           # Sleek interactive peer portal (Indian examples, 5-star & MCQ vote, screenshot box)
├── api/rewrite.js                       # Zero-key-exposure Vercel serverless LLM bot endpoint (/api/rewrite)
├── vercel.json                          # Clean URL config for live Vercel bot deployment
├── PROJECT_BRIEF.md                     # Research charter & 9 non-negotiable integrity rules
├── CITATION.cff                         # GitHub "Cite this repository" metadata
├── LICENSE                              # MIT License
│
├── assets/                              # Editorial README banners, Polaroid proof strip & themed chart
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
    <img src="assets/github_footer_banner.png" alt="Thoughtful Science, Built with Care — Zaveriya Salim Mulla" width="100%">
  </a>
</p>
