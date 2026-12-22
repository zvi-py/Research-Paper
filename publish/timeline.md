# Realistic Backward Publication Timeline (`timeline.md`)

**Starting Date:** 2026-12-21  
**Two Realistic Tracks:** (A) Near-term **CHI 2027 SRC** (`21 Jan 2027 AoE`) with Study 1 + Pre-Registered Study 2 Protocol, and (B) Full Empirical Manuscript (Study 1 + Study 2 RCT) for **PsyArXiv / Cyberpsychology / CSCW 2027**.

---

## Track A: CHI 2027 Student Research Competition (31 Days Out — Deadline: `2027-01-21 AoE`)

| Window | Milestone | Gate / Verification Needed |
|---|---|---|
| **21–28 Dec 2026** | Read the 5 Phase-1 papers; complete Study 1 multi-model collection (`>=3` distinct models once 503 clears / via OpenRouter or Groq free tiers) | Satisfies Master Brief multi-model requirement |
| **29 Dec 2026 – 4 Jan 2027** | Two human coders (Zaveriya + blind classmate) code `study1/data/human_coding_sheet_blind.csv` (`n=120`) and compute Cohen's $\kappa$ + automated-to-human agreement | Validates Study 1 coding scheme (`study1/codebook.md`) |
| **5–12 Jan 2027** | Finalize Study 2 pilot/protocol details, secure faculty mentor review + submit VTU IEC ethics packet; confirm CHI SRC travel feasibility (`May 10–14, 2027` in-person rule) | Mentor approval + travel check |
| **13–21 Jan 2027** | Write CHI 2027 SRC extended abstract (single/student-team authors ONLY—no advisor listed per official rule!) covering Study 1 empirical audit + Study 2 RCT design | Submit before `2027-01-21 AoE` |

---

## Track B: Full Paper (Study 1 + Study 2 Human RCT) — PsyArXiv & *Cyberpsychology* / *CSCW 2027*

| Window | Milestone | Gate |
|---|---|---|
| **Jan 2027** | VTU Institutional Ethics submission & written approval/exemption; build & test `study2/app/` (`React + Python + Postgres`) | **Gate 3 & Gate 4** |
| **Late Jan – Feb 2027** | Small feasibility pilot (`n=15–20` consented adults, procedural check only); lock **OSF pre-registration** (`study2/preregistration_draft.md`) | Pre-reg locked BEFORE main N |
| **Feb – Mar 2027** | Main randomized data collection (`Target N=471–628` for $d=0.35$ or documented student fallback N) + `T2` 24-hour follow-ups | Zero peeking / clean ITT logging |
| **Apr 2027** | Run pre-registered analysis pipeline (`study2_pipeline_template.py`), write full Discussion/Limitations, conduct Phase 6 3-reviewer simulation, deposit code/data on GitHub + Zenodo, post preprint on **PsyArXiv** & submit to ***Cyberpsychology*** (USD 0 APC) or **CSCW 2027** | **Gate 5** |
