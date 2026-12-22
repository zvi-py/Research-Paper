# Independent Zero-Cost Publication Guide (`publish/next_steps_guide.md`)

**Core Strategy (No University Affiliation, ₹0 / $0 Cost):**  
- **Publish Study 1 independently** (computational LLM behavior audit — **zero human participants**, so zero university IRB/ethics approval required).
- Archive **Study 2** strictly as an **open pre-registered protocol** (`study2/`) unless you later collaborate with an IRB-holding researcher.

---

## 1. Free Open-Science Setup (`$0`, No `.edu` Email Needed)
1. **ORCID (`https://orcid.org/`):** Register your free persistent researcher ID listing affiliation as `Independent Researcher`.
2. **GitHub + Zenodo DOI (`https://zenodo.org/`):** Link `https://github.com/zvi-py/ai-mediated-emotional-expression` to Zenodo to mint a permanent citable DOI for your `480`-output Study 1 dataset and code.
3. **PsyArXiv / OSF Preprints (`https://www.psyarxiv.org/`):** Free (`$0`) open-access preprint server issuing an immediate DOI with **no university email or author endorsement barrier**. *(Alternative: `arXiv cs.HC/cs.CL`, also `$0`, requires an existing arXiv author endorsement.)*

---

## 2. Finishing Study 1 to Peer-Review Standard (`$0`)
1. **Blind Human Coding Validation ($\kappa$):** Open [`study1/code/blind_coder_tool.html`](../study1/code/blind_coder_tool.html) in any browser, load `study1/data/human_coding_sheet_blind.csv`, have yourself (`Coder 1`) and one peer (`Coder 2`) score the 120 blind AI outputs, and run:
   ```bash
   python study1/code/compute_kappa.py path/to/human_coding_sheet_blind_CODED.csv
   ```
2. **3rd Non-Google Model Family (Recommended):** Run `run_study1_collect.py` (or extend to Groq/OpenRouter free-tier Llama/Qwen/Mistral) so Study 1 spans $\ge 3$ independent LLM architectures.

---

## 3. Submitting Independently at Zero Cost (`$0` APC)
- ***Cyberpsychology: Journal of Psychosocial Research on Cyberspace* (`https://cyberpsychology.eu/about`):** Verified **Diamond Open Access (`$0` author fee)**, **SSCI + Scopus + DOAJ** indexed (`IF 2025: 2.6`), explicitly welcoming independent authors regardless of affiliation or academic status. Send the pre-submission scope inquiry in [`cover_letter_and_summary.md`](cover_letter_and_summary.md) to `info@cyberpsychology.eu` first.
- **Zero-Cost Virtual NLP/HCI Workshops (ACL / EMNLP / NeurIPS / FAccT):** Free ACL Anthology / OpenReview proceedings (`$0` publication fee); confirm virtual-presentation fee waivers before submitting.
- **Ethics Boundary for Study 2:** Never collect human affect-manipulation data (`study2/`) without formal IRB clearance from an external ethics board or IRB-affiliated co-author.
