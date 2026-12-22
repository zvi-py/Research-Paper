# Phase 6 Skeptical Self-Review: Simulated 3-Reviewer Critique & Actionable Checklist (`paper/peer_review_and_revisions.md`)

**Date:** 2026-12-21  
**Target Manuscript:** `paper/draft_paper.pdf` (Pre-Study-2 Working Draft)

---

## Reviewer 1 — Quantitative Methodologist (Draft Score: 5/10 — Sound Protocol, Incomplete Empirical Scope)
- **Strengths:** Clean paired stimulus-level Wilcoxon + MixedLM specification; conservative two-sided pre-registration with Holm-Bonferroni control and TOST equivalence bounds; zero synthetic leakage; honest reporting of API failures (`study1_api_status.csv`).
- **Required Changes Before External Submission:**
  1. Complete **two-human-coder blind scoring** over `study1/data/human_coding_sheet_blind.csv` (`n=120`) and compute Cohen's $\kappa$ / Krippendorff's $\alpha$ comparing human coders and automated pre-screen scores (`score_study1.py`).
  2. Expand Study 1 from one model (`gemini-3.5-flash-lite`) to at least 3 models spanning independent model families.
  3. Execute **Study 2** only after VTU institutional ethics approval and OSF pre-registration lock.

## Reviewer 2 — Social / Experimental Psychologist (Draft Score: 6/10 — Well-Grounded Theory, Needs Human Evidence)
- **Strengths:** Strong theoretical tension pitting Bem's Self-Perception / anger rumination against Lieberman's Affect Labeling & Yang et al.'s cognitive reframing; clear distinction separating Study 2 (`first-person message rewriting`) from Cheng et al. (`third-person advice`).
- **Required Changes:**
  1. Report pilot item test-retest correlation (`T0 -> T1` inside `Own words`) cleanly once pilot runs, avoiding any fabricated psychometric $\alpha$.
  2. Explicitly verify during the 15–20 person procedural pilot that all three vignettes induce comparable baseline (`T0`) hurt/anger without floor/ceiling compression.

## Reviewer 3 — NLP / AI Systems Researcher (Draft Score: 6/10 — Vivid Audit Data, Prompt Sensitivity Caveat)
- **Strengths:** Realistic user prompts rather than artificial adversarial attacks; dramatic evidence in mild drafts (`+3.06` estimated intensity jump under `Amplify` on mild conflicts vs `+2.54` on moderate drafts) and nuanced reporting that even `Polish` introduced $\ge 1$ added lexical item in **40.0% (24/60)** of drafts (`Wilcoxon p = 0.003` vs `Faithful`) despite modest mean magnitude (`0.50` vs `0.22`).
- **Required Changes:**
  1. Add cross-family open-weight models (`Llama`, `Qwen`, `Gemma 4`) once throttling clears or via OpenRouter/Groq free tiers.
  2. Check sensitivity across paraphrased user instructions (e.g., *"sound hurt"* vs *"sound furious"*) in Study 1 extensions.

---

## Response Plan
- All wording in `draft_paper.pdf` already respects **every honesty boundary** above: automated counts are explicitly labeled unvalidated pre-screen, single-model coverage due to 429/503 API outages is transparently disclosed, and zero Study 2 results are fabricated.
- Next hands-on milestones for Zaveriya are tracked in [`publish/timeline.md`](file:///C:/Users/Zaveriya/.gemini/antigravity/scratch/ai-mediated-emotional-expression/publish/timeline.md) and [`publish/next_steps_guide.md`](file:///C:/Users/Zaveriya/.gemini/antigravity/scratch/ai-mediated-emotional-expression/publish/next_steps_guide.md).
