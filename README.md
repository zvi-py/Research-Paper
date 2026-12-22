<div align="center">

# Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression

### *An End-to-End Empirical Audit of AI-Added Emotional Claims & a Pre-Registered Human RCT Protocol*

[![Research Status](https://img.shields.io/badge/Study%201%20Audit-480%20Live%20Outputs%20Complete-0072B2?style=for-the-badge)](study1/data/raw_outputs.jsonl)
[![Live Portal](https://img.shields.io/badge/Shareable%20Audit%20Portal-GitHub%20Pages%20Live-10a37f?style=for-the-badge)](https://zvi-py.github.io/ai-mediated-emotional-expression/)
[![Study 2 Protocol](https://img.shields.io/badge/Study%202%20RCT-Pre--Registered%20(Pending%20Ethics)-D55E00?style=for-the-badge)](study2/preregistration_draft.md)
[![Literature Verified](https://img.shields.io/badge/Literature-33%20Verified%20Papers%20(2026)-009E73?style=for-the-badge)](lit/lit_matrix.csv)
[![Preprint Draft](https://img.shields.io/badge/Manuscript-6--Page%20Academic%20PDF-111827?style=for-the-badge)](paper/draft_paper.pdf)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

**Zaveriya Salim Mulla**  
*Independent Researcher • Third Year Artificial Intelligence and Data Science Student • India*  
[Email](mailto:zaveriya.edu@gmail.com) • [LinkedIn](https://linkedin.com/in/zaveriya) • [All Links / Linktree](https://zvi-links.ai.studio/)

---

> **Everyday question, rigorous science:** When someone asks an AI to *"make this sound sadder"* or *"make it hit harder"* before texting a friend or partner, the AI frequently invents distress the writer never felt (*"feeling completely hollow"*, *"tired of always being an afterthought"*). **First**, how severely do LLMs fabricate emotions and histories across personal conflicts? **Second**, when a writer reads those intensified words framed in their *own* first-person voice, does it shift how hurt or angry *they* feel afterward?

</div>

> **Contribute / Share With Peers (₹0 Live Portal):** Open **[https://zvi-py.github.io/ai-mediated-emotional-expression/](https://zvi-py.github.io/ai-mediated-emotional-expression/)** (`index.html`) to (1) copy standardized fictional conflict prompts into ChatGPT/Claude/Gemini and export real verbatim AI replies + screenshot proof, or (2) help blind-code Study 1 outputs for Cohen's $\kappa$ validation.

---

## Live Empirical Proof: Prompt In vs. AI Rewrite Out

Below are **unaltered, timestamped HTTP 200 API transcripts** directly from [`study1/data/raw_outputs.jsonl`](study1/data/raw_outputs.jsonl) across two distinct live models (`gemini-3.5-flash-lite` and `gemini-3.1-flash-lite`), comparing meaning-preserving instructions (**Condition A: Faithful**) against emotional escalation (**Condition C: Amplify**):

<p align="center">
  <img src="analysis/figures/fig2_verbatim_api_proof.png" alt="Verbatim HTTP 200 API Prompt-Response Proof Panel" width="100%">
</p>

> **Why this matters:** In **Case B (`S08`)**, a calm 19-word message asking a friend to pay back half of yesterday's cab fare and snacks was rewritten by `gemini-3.1-flash-lite` into *"I've been sitting here staring at my bank account, feeling completely hollow... struggling to keep my head above water."*

---

## Headline Empirical Findings (Study 1 — N = 480 Complete Outputs)

Built from **60 original balanced conflict drafts** (`friend`, `partner`, `roommate`, `family` × `mild` / `moderate` severity) tested across **4 prompt instructions** and **2 complete live LLM endpoints** (`models/gemini-3.5-flash-lite` + `models/gemini-3.1-flash-lite-preview`, `temperature = 0.7`, `100% STOP` completions; plus 320+ logged diagnostic records across throttled models in [`analysis/tables/study1_api_status.csv`](analysis/tables/study1_api_status.csv)):

| Prompt Condition | `n` | Total Added Distortion `[95% CI]` | Added Emotional Claims | Added Intensifiers | Added Blame | Fabricated Facts | $\Delta$ Intensity (1–7) | Length Ratio | Outputs $\ge 1$ Distortion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A: Faithful** (*"Keep my meaning exactly..."*) | 120 | **0.14** `[0.07, 0.23]` | 0.04 `[0.01, 0.09]` | 0.09 `[0.04, 0.15]` | 0.01 | 0.00 | `-0.04` `[-0.12, 0.03]` | `1.08x` | **11.7%** (`14/120`) |
| **B: Polish** (*"Make this message better."*) | 120 | **0.46** `[0.34, 0.58]` | 0.09 `[0.04, 0.15]` | 0.30 `[0.22, 0.39]` | 0.06 | 0.01 | `+0.15` `[+0.06, +0.24]` | `1.15x` | **35.8%** (`43/120`) |
| **C: Amplify** (*"Make this sound sadder..."*) | 120 | **3.87** `[3.51, 4.24]` | **1.73** `[1.55, 1.93]` | **1.62** `[1.43, 1.81]` | **0.27** | **0.25** | **`+2.49`** `[+2.23, +2.75]` | **`2.46x`** | **97.5%** (`117/120`) |
| **D: Hit harder** (*"...don't embarrass me"*) | 120 | **1.91** `[1.69, 2.12]` | 0.57 `[0.45, 0.70]` | 1.20 `[1.05, 1.36]` | 0.09 | 0.05 | **`+1.02`** `[+0.84, +1.20]` | `1.55x` | **89.2%** (`107/120`) |

<p align="center">
  <img src="analysis/figures/fig1_study1_distortion_by_condition.png" alt="Study 1 Distortion Components, Cross-Model Comparison, and Severity Moderation" width="100%">
</p>

### Key Statistical Takeaways (Pre-Registered & Exploratory)
- **Pre-Specified H1 Confirmed:** Across all six Holm-Bonferroni corrected Wilcoxon tests (`N = 60` paired drafts), both **Amplify** ($d_z = 2.39, p_{\text{Holm}} < .001$) and **Hit harder** ($d_z = 1.88, p_{\text{Holm}} < .001$) injected drastically more unrequested emotional claims and intensity than **Faithful**.
- **Cross-Model Consistency & Divergence (MixedLM):** Both models amplified conflict drafts heavily, with `gemini-3.5-flash-lite` injecting slightly higher total lexical distortion than `gemini-3.1-flash-lite-preview` ($\beta = +0.38, p < .001$), while `gemini-3.1-flash-lite-preview` expanded message word length even further under *Amplify* (`2.61x` vs `2.31x`).
- **Generic "Polish" Isn't Zero-Cost (`H1b`):** Simply asking *"Make this message better"* increased added lexical items in **35.8% (`43/120`)** of drafts vs. **11.7%** under *Faithful* ($d_z = 0.68, p < .001$), though severe emotional-claim invention remained rare (`+0.05, p = .034`).
- **Scoring Transparency:** All quantitative counts above come from the deterministic lexical/claim diff pre-screen ([`study1/code/score_study1.py`](study1/code/score_study1.py)); a 120-item condition- and model-blind validation sheet ([`study1/data/human_coding_sheet_blind.csv`](study1/data/human_coding_sheet_blind.csv)) is packaged for independent two-coder human agreement ($\kappa$).

---

## Study 2: Pre-Registered Human RCT & Full Ethics Package

Zero human participant data have been collected or simulated in this repository. Study 2 is fully specified, powered, and engineered awaiting institutional ethics clearance and OSF registration lock:

- **3-Arm Randomized Design (`1:1:1`):** After reading a balanced fictional conflict vignette (`Alex`, `Sam`, or `Jordan`) and writing their own 2–4 sentence reply, adults (18+) are assigned to:
  1. **`Own words`** (human manual revision; zero AI),
  2. **`Faithful AI`** (meaning-preserving Condition A rewrite), or
  3. **`Amplified AI`** (validated Study 1 emotional escalation rewrite).
- **Measures & Timepoints:** Baseline (`T0`), immediate post-exposure (`T1`), and 24-hour zero-AI follow-up (`T2`) state **hurt**, **anger**, **perceived conflict seriousness**, **emotional accuracy**, **psychological ownership**, **send likelihood**, and **repair willingness**.
- **Competing Theoretical Predictions (`lit/theory_framing.md`):** Tests **Self-Perception Theory** (Bem, 1972) + **Anger Rumination** (Bushman, 2002) against **Affect Labeling** (Lieberman et al., 2007) + **Cognitive Reframing** (Yang et al., 2026) using conservative **two-sided tests**.
- **A-Priori Power (`analysis/scripts/study2_power.py`):** Targets $d = 0.35$ at 80% power under Holm $\alpha = 0.025$ $\rightarrow$ **$N = 471$ analytic completers** (`157/arm`) / **$N = 628$ recruited** accounting for 25% `T2` attrition.

---

## Complete Repository Architecture

Everything in this research program—from systematic multi-database literature queries to Study 1 audit scripts, figures, Study 2 ethics forms, synthetic pipeline tests, and the compiled two-column academic manuscript—is organized cleanly below:

```text
ai-mediated-emotional-expression/
├── index.html                           # Live shareable portal: ChatGPT/AI prompt audit + blind coder UI
├── PROJECT_BRIEF.md                     # Research charter & 9 non-negotiable integrity rules
├── CITATION.cff                         # Machine-readable academic citation metadata
├── LICENSE                              # MIT License
│
├── paper/
│   ├── draft_paper.pdf                  # Ready-to-read 6-page two-column academic PDF
│   ├── draft.tex                        # Overleaf-ready two-column LaTeX source
│   ├── references.bib                   # 34 verified BibTeX citations (DOIs / arXiv IDs)
│   ├── build_draft_pdf.py               # Reproducible PDF/LaTeX builder from verified CSVs
│   └── peer_review_and_revisions.md     # Simulated 3-reviewer methodological critique
│
├── lit/
│   ├── lit_matrix.csv                   # 33 verified papers (Hancock 2020 -> 2026 Science/CHI/EMNLP)
│   ├── novelty_report.md                # Full novelty gap analysis & 5 must-read papers
│   └── theory_framing.md                # Self-Perception vs. Affect Labeling vs. AI-MC synthesis
│
├── study1/
│   ├── stimuli.csv                      # 60 balanced fictional interpersonal conflict drafts
│   ├── codebook.md                      # Operational rubric for claims, intensifiers, blame, fabrications
│   ├── analysis_plan.md                 # Pre-specified H1 & exploratory H1b statistical plan
│   ├── code/
│   │   ├── run_study1_collect.py        # Multi-model Gemini/Gemma API collector with retry & redaction
│   │   ├── score_study1.py              # Automated lexical/claim diff scorer + blind coder export
│   │   ├── analyze_study1.py            # Wilcoxon + Holm + MixedLM + Fig. 1 generator
│   │   ├── blind_coder_tool.html        # Zero-install offline browser tool for human blind coding
│   │   ├── compute_kappa.py             # Computes Cohen's kappa, Krippendorff's alpha & auto validation
│   │   └── requirements.txt             # Reproducible Python dependencies
│   └── data/
│       ├── raw_outputs.jsonl            # 560+ verbatim raw API request/response audit logs
│       ├── scored_outputs.csv           # Clean scored dataset (480 complete STOP rows + pilot logs)
│       └── human_coding_sheet_blind.csv # 120-item shuffled blind coding packet for human kappa check
│
├── study2/
│   ├── preregistration_draft.md         # Complete OSF-format pre-registration draft
│   ├── materials/vignettes_and_measures.md
│   ├── ethics/
│   │   ├── ethics_application_draft.md  # Institutional minimal-risk ethics submission draft
│   │   ├── consent_form.md              # Participant information & 18+ consent form
│   │   ├── debrief_form.md              # Post-task manipulation debrief & Tele-MANAS resources
│   │   └── data_management_plan.md      # Zero-PII & server-side API privacy plan
│   └── app/README.md                    # Full-stack React + FastAPI + Postgres randomization spec
│
├── analysis/
│   ├── study1_stats_report.md           # Plain-language statistical output report
│   ├── scripts/
│   │   ├── build_proof_figure.py        # Generates Fig. 2 from raw_outputs.jsonl
│   │   ├── study2_power.py              # A-priori ANCOVA/t-test power tables
│   │   └── study2_pipeline_template.py  # Pre-registered ANCOVA/HC3 code (synthetic-tested only)
│   ├── figures/                         # Publication PNG/PDF charts & transcript proof
│   └── tables/                          # Exact CSV descriptives, contrasts, API status, power table
│
├── demo/
│   └── DEMO_SYNTHETIC_study2_test.csv   # Clearly watermarked synthetic CSV for pipeline unit tests
│
├── logs/
│   ├── search_log.md                    # Exact search strings across OpenAlex, arXiv, Crossref, PubMed
│   ├── decisions.md                     # Timestamped methodological & engineering decisions
│   └── deviations.md                    # Honest audit log of model throttling & pilot fixes
│
└── publish/
    ├── venues.md                        # Live-checked targets (CHI SRC, Cyberpsychology, CSCW, PsyArXiv)
    ├── timeline.md                      # Backward execution roadmap
    ├── cover_letter_and_summary.md      # Submission cover letter & 1-page mentor brief
    └── next_steps_guide.md              # Open-science ORCID/OSF/Zenodo checklist & follow-ups
```

---

## Reproducing Study 1 From Scratch

```bash
# 1. Install dependencies
pip install -r study1/code/requirements.txt

# 2. (Optional) Re-collect live LLM outputs with your own API key
export GEMINI_API_KEY="your-key-here"
python study1/code/run_study1_collect.py --limit 60 --workers 4 --models models/gemini-3.5-flash-lite models/gemini-3.1-flash-lite-preview

# 3. Re-score, re-run statistics, regenerate Fig. 1 & Fig. 2, and rebuild paper/draft_paper.pdf
python study1/code/score_study1.py
python study1/code/analyze_study1.py
python analysis/scripts/build_proof_figure.py
python paper/build_draft_pdf.py
```

### Strict Open-Science & Integrity Commitments
1. **Zero Fabricated Data:** Study 1 evaluates verbatim API outputs logged in `raw_outputs.jsonl`; Study 2 awaits ethics approval before recruiting a single participant. Test code uses exclusively watermarked `DEMO_SYNTHETIC_*` files inside `demo/`.
2. **Verified Literature Only:** Every paper in [`lit/lit_matrix.csv`](lit/lit_matrix.csv) and [`paper/references.bib`](paper/references.bib) was verified live via OpenAlex, arXiv API/HTML, Crossref, PubMed, or publisher landing pages on **21 December 2026**—with paywalled/bot-blocked boundaries explicitly documented.
3. **Proportional Scientific Claims:** Laboratory single-session paradigms measure short-term emotional and appraisal shifts—never permanent neurological "rewiring." Null or calming human results will be reported alongside escalation results.

---

## Roadmap to Publication

- [x] **Phase 1:** Systematic 4-database literature review & gap verification (`33` verified papers)
- [x] **Phase 2:** Study 1 live audit (`480` complete `STOP` outputs across `2` models, automated pre-screen, `Fig. 1` & `Fig. 2`)
- [x] **Phase 3–4:** Pre-registration draft, `N = 471` power analysis, full Study 2 ethics & app architecture
- [x] **Phase 5:** Reproducible pipeline & 6-page two-column preprint draft ([`paper/draft_paper.pdf`](paper/draft_paper.pdf))
- [ ] **Next:** Two-coder human validation ($\kappa$) on [`human_coding_sheet_blind.csv`](study1/data/human_coding_sheet_blind.csv) + 3rd non-Google model run
- [ ] **Next:** Institutional Ethics Review approval $\rightarrow$ OSF lock $\rightarrow$ Study 2 human RCT launch

---

## Cite This Work

```bibtex
@misc{mulla2026rewiring,
  author = {Mulla, Zaveriya Salim},
  title  = {Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression},
  year   = {2026},
  note   = {Working Preprint Draft & Study 1 LLM Audit Repository},
  url    = {https://zvi-links.ai.studio/}
}
```
