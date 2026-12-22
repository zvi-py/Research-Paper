# Data Management & AI Privacy Plan (`data_management_plan.md`)

**Status:** Draft for ethics committee & faculty mentor review. Zero human data collected.

1. **Data Minimization:**
   - Do **not** collect names, phone numbers, IP addresses (strip server-side before database write), or real private conflict stories.
   - All prompts in Study 2 instruct participants to respond exclusively to one of three fictional scenarios (`Alex`, `Sam`, `Jordan`) and explicitly warn against typing real names or sensitive personal identifiers.
2. **Participant Identifiers & 24-Hour Follow-Up:**
   - Participants receive a random UUID/token (`participant_id`) linking Session 1 (`T0`, `T1`) and Session 2 (`T2`).
   - If follow-up reminders use email/contact handles, contact handles are stored in an isolated ephemeral lookup table separate from research data and **permanently deleted** within 14 days of study closure (or immediately upon withdrawal).
3. **Server-Side AI Processing & Provider Terms:**
   - All LLM calls happen **strictly server-side** (API keys never reach browser JavaScript).
   - Only the participant's short fictional draft text + condition system prompt are sent to the API endpoint.
   - Prior to deployment, the lead researcher must confirm the active API tier's data-retention/zero-training policy (e.g., paid Google AI Studio / Cloud Gemini API zero-data-retention tier vs. free tier where prompts may be reviewed under Google's standard Gemini API free-tier terms—**free-tier logging must be disclosed transparently in consent if free tier is used**, or switch to a zero-retention endpoint before collecting human text).
4. **Access Control & Retention:**
   - Raw anonymized study exports live in access-controlled storage outside Git (never committed to public repositories).
   - Fully de-identified aggregate & text-coded CSVs (after manual verification that no stray PII was typed into free-text boxes) will be archived with an OSF/Zenodo DOI upon manuscript submission.
