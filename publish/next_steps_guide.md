# Practical Guide: Ethics, Infrastructure, Open Science & Next Steps (`publish/next_steps_guide.md`)

---

## 1. Set Up Your Research Infrastructure (Free)
1. **ORCID (`https://orcid.org/`):** Register a free persistent researcher ID before submitting preprints or conference abstracts.
2. **OSF (`https://osf.io/`):** Create an OSF project linked to your GitHub repo (`words-we-never-felt`) and submit the **locked pre-registration** (`study2/preregistration_draft.md`) *before* recruiting any main Study 2 human participant.
3. **GitHub + Zenodo DOI:** Once Study 1 human $\kappa$ coding and Study 2 data collection finish, connect the public GitHub repository (code, prompts, anonymized CSVs—NEVER raw API keys or contact emails) to `zenodo.org` to mint a permanent citable DOI.

---

## 2. Approaching Your Faculty Mentor & Psychology Collaborator
- **Departmental Engineering Mentor (VTU AI & DS):** Share `publish/cover_letter_and_summary.md` + `study1_stats_report.md`. Ask them to review the server-side AI architecture (`study2/app/README.md`) and co-sign the institutional ethics application (`study2/ethics/ethics_application_draft.md`).
- **Psychology Collaborator (for Study 2 Construct Rigor):** Ask a psychology faculty member to review `study2/materials/vignettes_and_measures.md` for vignette realism, ethical debrief phrasing, and demand-characteristic control.
- **Co-Authorship Rules:** Agree upfront in writing on CRediT roles (Conceptualization, Data Curation, Software, Formal Analysis, Writing). Remember: if submitting an extended abstract to **CHI 2027 SRC**, official rules strictly forbid listing advisors as co-authors (acknowledge them instead).

---

## 3. Completing the Missing Empirical Pieces Before Journal Submission
1. **Human Double-Coding Validation (Study 1):** Have you and one classmate (blind to model and condition) independently score all 120 shuffled items in `study1/data/human_coding_sheet_blind.csv`. Compute Cohen's $\kappa$ / Krippendorff's $\alpha$ between humans and against our automated pre-screen (`study1/code/score_study1.py`).
2. **Multi-Model Completion (Study 1):** Re-run `run_study1_collect.py` across 2+ additional models from distinct providers (e.g., open-weight Llama/Qwen via Groq/OpenRouter free tiers, plus `gemma-4-26b-a4b-it` / `gemini-3-flash` once 503/daily caps reset) to complete the pre-specified $\ge 3$-model comparison.
3. **Ethics Approval + Study 2 Launch:** Obtain written VTU ethics clearance/exemption, deploy `study2/app/`, run a 15–20 adult procedural pilot (check comprehension only, no p-hacking!), lock OSF pre-registration, and collect the full powered sample.

---

## 4. Follow-Up Studies Once This Paper Is Done
- **Follow-up 1 (Cultural/Linguistic Moderation):** Replicate Study 2 with Hinglish/code-mixed Indian interpersonal drafts (already anticipated in Study 1 brief notes).
- **Follow-up 2 (Dyadic Recipient Loop):** Pair actual senders and friends/partners to test whether AI-amplified messages escalate two-sided real conversation trajectories.
