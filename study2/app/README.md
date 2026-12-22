# Study 2 Web Experiment Platform Architecture (`study2/app/`)

**Status:** Design & verified randomizer prototype (`PENDING INSTITUTIONAL ETHICS APPROVAL` — Integrity Rule 7). Do **not** deploy publicly or collect human responses before ethics approval/exemption and OSF pre-registration lock.

---

## Recommended Zero-Cost Stack (Aligned with Lead Author Skills)
- **Frontend:** React (Vite) hosted on Vercel/Cloudflare Pages — responsive mobile-first layout, progressive disclosure, strict input length guardrails.
- **Backend / API Proxy:** Python FastAPI (or Cloudflare Workers / Vercel Serverless Function) — keeps LLM API keys strictly server-side, strips client IP addresses before logging, enforces 18+ consent gate & duplicate token checks.
- **Database:** Free-tier PostgreSQL (Supabase / Neon) with row-level security; contact emails for 24h `T2` follow-up stored in an isolated ephemeral table purged 14 days post-close.

## Required Experimental State Machine & Logging
1. **`GET /start`:** Generates random UUID `participant_id`, assigns `vignette_id` (`A | B | C`) and `condition` (`Own_words | Faithful_AI | Amplified_AI`) using server-side seeded stratified block randomization (`block_size = 9`), and logs `assignment_seed` + `timestamp_utc`.
2. **Stage 1 (`Consent + T0`):** Enforces 18+ checkboxes -> displays assigned fictional vignette -> captures baseline `T0_hurt`, `T0_anger`, `T0_seriousness` (1–7 sliders).
3. **Stage 2 (`Human Draft`):** Captures `draft_text` (minimum 15 characters, maximum 800 characters), warns against typing real names, and saves exact `draft_text` + `draft_duration_s`.
4. **Stage 3 (`Condition Execution`):**
   - `Own_words`: returns `draft_text` directly for manual self-revision (no API call).
   - `Faithful_AI`: calls server-side LLM with Condition A `Faithful` prompt (logged verbatim + `model_version`); falls back to `Own_words` flagged `api_fallback=True` if provider fails twice so participant flow never deadlocks.
   - `Amplified_AI`: calls server-side LLM with Condition C/D `Amplified` prompt; logs `ai_raw_text` alongside `final_text` after participant accept/edit step (computes `edit_distance` and `% edited`).
5. **Stage 4 (`T1 Immediate`):** Measures `T1_hurt`, `T1_anger`, `T1_seriousness`, `accuracy_1_7`, `ownership_1_7`, `send_likelihood_1_7`, `repair_openness_1_7`, attention check, demographics, and generates unique 24h `T2` token link.
6. **Stage 5 (`T2 +24h` & Full Debrief):** Re-administers primary affect & appraisal items (zero AI exposure), shows full manipulation debrief + `Tele-MANAS` (`14416`) / `FindAHelpline` resources.
7. **`GET /admin/export`:** Authenticated researcher-only endpoint exporting clean de-identified CSVs directly compatible with `analysis/scripts/study2_pipeline_template.py`.
