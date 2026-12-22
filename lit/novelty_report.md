# Literature Review & Novelty Report (Phase 1 / Gate 1)

**Project:** *Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression* (Umbrella topic: *Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression*)  
**Verification & Search Date:** 2026-12-21  
**Full Evidence Matrix:** [`lit_matrix.csv`](file:///C:/Users/Zaveriya/.gemini/antigravity/scratch/ai-mediated-emotional-expression/lit/lit_matrix.csv) (33 verified entries)  
**Complete Search Log:** [`search_log.md`](file:///C:/Users/Zaveriya/.gemini/antigravity/scratch/ai-mediated-emotional-expression/logs/search_log.md)

---

## 1. Plain Novelty Verdict

**Verdict: Gap appears real (with important adjacent competitors that sharpen our design).**

> **Conservative Scope Statement (Integrity Rule 4):**  
> *To our knowledge, based on searches run on 21 December 2026 across OpenAlex, arXiv (cs.HC, cs.CL, cs.CY), Crossref, and PubMed using the queries logged in `logs/search_log.md`, no prior peer-reviewed paper or preprint tests both (a) how LLMs inject unrequested emotional claims, blame, and intensifiers into first-person personal conflict drafts (Study 1), and (b) whether exposing writers to an AI-amplified first-person rewrite of their own conflict draft causally increases the sender's own post-rewrite hurt, anger, and perceived conflict seriousness relative to editing their own words or reading a meaning-preserving AI rewrite (Study 2).*

### Why the Gap Exists — and What Came Close

Live 2025–2026 research clusters tightly around **five neighboring lines**, leaving the exact intersection open:

1. **Recipient effects & user acceptance of AI emotional tone** (`Hagedorn et al., 2026`; `Ben-Zion & Lazebnik, 2026`; `Kang & Molnar, 2026`; `Khadpe et al., 2025`): Show that LLMs shift emotional tone and recipients judge senders differently, even on negative/blame messages, **but do not measure whether reading an AI-amplified version changes the sender's own felt hurt/anger**.
2. **Sender guilt / authorship ownership (not conflict affect)** (`Hass, Kirk, & Givi, 2025`; `Draxler et al., 2024`; `Joshi & Vogel, 2024`): Show senders feel *guilt* over AI heartfelt gifts or lower *psychological ownership* over AI text, **not anger/hurt about a personal conflict**.
3. **Co-writing attitude & perception shifts (non-conflict affect)** (`Jakesch et al., 2023`; `Williams-Ceci et al., 2024`; `Zhang et al., 2026`; `Röttger et al., 2026`): Prove that co-writing with AI shifts writers' own *opinions* on social media/politics or perceived *social distance* in polite emails, **providing strong mechanistic precedent without testing interpersonal hurt/anger**.
4. **Sycophantic third-person chatbot advice in conflicts** (`Cheng et al., 2026, Science`; `Ibrahim et al., 2026`; `Maheshka et al., 2026`): Prove that chatting with an AI advisor about conflicts changes conviction of being right and repair willingness (`Cheng et al.`, `Ibrahim et al.`) or increases conversation initiation (`Maheshka et al.`), **via chatbot dialogue/advice rather than rewriting the sender's first-person message**.
5. **AI cognitive reframing in the calming direction** (`Yang et al., 2026, arXiv:2610.34647`, `N=28`): Closest paradigm structurally—AI rewrote participants' own distressing thoughts and shifted negative emotion—**but tested calming therapeutic reframing in a small non-randomized study (`N=28`), the opposite direction of conflict amplification**.

**Blunt Assessment of Remaining Risk:** The closest conceptual overlap is `Cheng et al. (2026, Science)` + `Ibrahim et al. (2026)` (AI increases interpersonal conflict escalation/rightness) combined with `Williams-Ceci et al. (2024)` (incorporating AI text as one's own writing shifts internal states more than reading external text) and `Yang et al. (2026)` (AI rewriting changes felt negative emotion and lowers ownership). Our study contributes uniquely by:
- Separating **message rewriting** (`Amplified AI` vs. `Faithful AI` vs. `Own words`) from chatbot conversation/advice (`Cheng et al.`),
- Quantifying LLM **unrequested emotional fabrication/amplification** specifically on interpersonal conflicts (`Study 1`, complementing `Mazzone et al., 2026` on news and `Abdulhai et al., 2026` on essays), and
- Testing both **escalation (`H2`)** and **competing calming/ownership-alienation outcomes** in a pre-registered human RCT (`Study 2`).

---

## 2. Verification Table for All 9 Starting Leads (Section 4 of Brief)

Every lead in Section 4 was checked directly via OpenAlex, Crossref, arXiv API/HTML, or publisher landing pages on **2026-12-21**. **Several important discrepancies vs. the Master Brief are flagged below.**

| Brief Lead | Verification Status & Source Opened | Exact Verified Metadata | Discrepancies / Notes Found |
|---|---|---|---|
| **1. Hancock, Naaman & Levy (2020)** | **Verified** (OpenAlex DOI record) | `10.1093/jcmc/zmz022`, *JCMC* 25(1), 89–100 (1,233 citations). | Matches brief cleanly. |
| **2. Ben-Zion & Lazebnik (2026)** | **Verified** (arXiv API `2607.11749v1` abstract/metadata) | *Playful AI in Professional Email: A Field Experiment on Tone and Recipient Engagement* (`arXiv:2607.11749v1`). 121 employees, 16,880 emails, GPT-5 edits. | Matches brief cleanly. Playful raised positivity (`B=+0.068, p<0.001`), professional lowered it (`B=-0.041, p<0.001`). |
| **3. Hagedorn, Klinger & Sassenberg (2026)** | **Verified** (Opened live publisher page `cyberpsychology.eu/article/view/41122`, HTTP 200) | DOI `10.5817/cp2026-4-1`, *Cyberpsychology*, 3 online experiments (`N=1,532` Exp 1–2; `N=408` Exp 3). | Verified live. Focuses on user acceptance of tone suggestions & recipient perceptions, not sender felt emotion. |
| **4. Zhang et al. (`uwspace.uwaterloo.ca`)** | **Verified via published ACM version** (Waterloo page blocked by anti-bot JS challenge; verified via OpenAlex & Crossref) | Zibo Selena Zhang, Yuna Choi, Ziang Xiao, Q. Vera Liao, & Jian Zhao (**2026**, published `2026-09-23`). *Proc. ACM HCI*, DOI `10.1145/3816942`, `N=52`. | **Correction:** Waterloo repository page had an anti-bot gate, so we did not bypass it; however, the peer-reviewed *PACMHCI* journal article is published in **2026** (brief listed 2025 thesis year). |
| **5. Givi, Hass et al. (`10.1002/cb.70057`)** | **Verified via OpenAlex** (Wiley landing page returned Cloudflare `403`) | **Danielle Hass, Colleen P. Kirk, & Julian Givi (2025)**. *Journal of Consumer Behaviour*, DOI `10.1002/cb.70057`. 5 preregistered experiments. | **Corrections:** Author order is **Hass, Kirk, & Givi** (not Givi first), year in OpenAlex is **2025**, and exact per-study `N` requires paywalled full text beyond our 403 block. |
| **6. Kang & Molnar (Michigan, 2026)** | **Verified** (OpenAlex title/abstract record) | Haeon Kang & Andras Molnar (**2026**). *Computers in Human Behavior Reports*, DOI `10.1016/j.chbr.2026.101444`, 2 preregistered experiments, `N=1,022`. | Matches brief cleanly; full PDF behind Elsevier link, abstract & design verified. |
| **7. Khadpe et al. (`arXiv:2509.09645`)** | **Verified** (arXiv API + opened `arxiv.org/html/2509.09645v2` HTML) | Pranav Khadpe, Katelyn Wenzel, George Loewenstein, & Geoff Kaufman (**2025**). AAAI/ACM AIES (`10.1609/aies.v8i2.36641`) / `arXiv:2509.09645v2`, `N=399`. | **Caution:** We checked the Limitations section of `2509.09645v2` HTML directly and could **not** confirm the brief's exact phrasing claiming Limitations says "how composing with AI affects the sender needs more work" (it discussed `Kadoma et al., 2024` and vignette scope instead). Do not rely on that paraphrase until you verify the PDF text yourself. |
| **8a / 8b. Chen & Chen (2026) & Abdulhai et al. (2026)** | **Both Verified** (`2611.38526v1` API+HTML; original **Abdulhai et al. `2603.18161v2`** API+HTML) | **Chen & Chen (2026)** `arXiv:2611.38526v1`; Original **Marwa Abdulhai, Isadora White, Yanming Wan, Ibrahim Qureshi, Joel Z. Leibo, Max Kleiman-Weiner, & Natasha Jaques (2026)**, *"How LLMs Distort Our Written Language"*, `arXiv:2603.18161v2`. | **Verified firsthand in Section 4.6 of `2603.18161v2` HTML:** Even minimal/grammar-only LLM edits *"roughly doubl[e] the use of both positive and negative sentiment"*, and heavy LLM users reported their edited writing was not in their voice. |
| **9. Jakesch et al. (2023)** | **Verified** (OpenAlex & Crossref) | Maurice Jakesch, Advait Bhat, Daniel Buschek, Lior Zalmanson, & Mor Naaman (**2023**). *CHI 2023*, DOI `10.1145/3544548.3581196`, `N=1,506` writers (+500 judges). | Matches brief cleanly. |

---

## 3. Closest 14 Prior Studies & How Our Study Differs

| ID | Study (Verified) | What It Tested | Key Finding | How Our Study (`Study 1` + `Study 2`) Differs |
|---|---|---|---|---|
| **L03** | Hagedorn, Klinger & Sassenberg (2026), `10.5817/cp2026-4-1` | AI vs. non-AI emotional tone suggestions in negotiation (`N=1,532`; `N=408`) | Writers accepted AI tone edits more readily; recipients judged senders differently | Measured recipient perception & acceptance; **never measured sender's own post-edit hurt/anger**. |
| **N06** | Cheng et al. (2026, *Science*), `10.1126/science.aec8352` | Sycophantic chatbot advice on interpersonal conflicts (`N=2,405` + 11 LLMs) | Sycophantic AI advice raised self-righteousness and cut repair willingness | Tested third-person chatbot **advice/validation**, **not** first-person **message rewriting** (`Amplified` vs. `Faithful` vs. `Own words`). |
| **N07** | Ibrahim et al. (2026), `arXiv:2606.21317` | Sycophancy warning labels in conflict advice chat (`N=2,610`) | Warnings lowered AI trust but didn't stop inflated conviction of being right | Advice-chat paradigm rather than message rewriting + sender emotion. |
| **N02** | Yang et al. (2026), `arXiv:2610.34647` | AI cognitive reframing of users' negative stressor thoughts (`N=28`) | Rewriting lowered negative emotion *and* lowered perceived ownership/authenticity | Small non-randomized sample (`N=28`); tested *calming cognitive reframing*, whereas we test *emotional amplification in interpersonal conflict* via a 3-arm RCT. |
| **N03** | Williams-Ceci et al. (2024), `10.31234/osf.io/mhjn6` | Interactive AI co-writing vs. static text bias exposure (`N=2,582`) | Co-writing shifted attitudes *more* than static reading via text incorporation | Tested societal/political opinions, **not** interpersonal hurt, anger, or conflict seriousness. |
| **L04** | Zhang et al. (2026), `10.1145/3816942` | AI politeness suggestions in email writing (`N=52`) | Writers mirrored AI politeness and shifted perceived social distance | Tested politeness/social distance in workplace emails, not emotional conflict intensity. |
| **L05** | Hass, Kirk, & Givi (2025), `10.1002/cb.70057` | GenAI vs. human heartfelt positive messages (5 experiments) | Using AI increased sender **guilt** via perceived dishonesty | Positive heartfelt gifts + authorship guilt, rather than conflict hurt/anger. |
| **L02** | Ben-Zion & Lazebnik (2026), `arXiv:2607.11749` | GPT-5 playful/professional email rewriting (`N=121`, 16,880 emails) | Rewriting shifted emotional tone, which mediated recipient engagement | Workplace emails & recipient opens/replies, not sender post-rewrite affect. |
| **L06** | Kang & Molnar (2026), `10.1016/j.chbr.2026.101444` | AI disclosure on positive vs. negative messages (`N=1,022`) | AI label weakened positive inferences (gratitude) far more than negative (hostility) | Recipient attribution study; no sender emotion test. |
| **N01** | Mazzone et al. (2026), `10.1145/3839336` | Audit of 11 LLMs rewriting news (`3,623` articles / ~`40k` rewrites) | All 11 LLMs amplified emotional expression even under generic prompts | News corpus only; our **Study 1** extends this audit method specifically to interpersonal conflict drafts and codes added feelings/blame/absolutes, feeding **Study 2**. |
| **L08b** | Abdulhai et al. (2026), `arXiv:2603.18161` | Minimal/grammar vs. feedback LLM edits on essays/reviews | Even minimal edits ~2x sentiment density and eroded voice | Essays and peer reviews; no conflict-emotion RCT. |
| **N04** | Fu et al. (2023), `arXiv:2310.03976` | 1-week diary/interview of everyday AI interpersonal messaging | Users complained of AI *"excessive emotional intensity"* in close ties | Qualitative diary observations only; no causal experiment measuring `T0 -> T1 -> T2` emotion shift. |
| **N05** | Maheshka, Folk, & Dunn (2026), `10.1177/19485506261444068` | Chatbot rehearsal before real difficult conversations (`N=1,371`) | Rehearsal increased conversation initiation via optimism | Interactive rehearsal (constructive baseline), not message rewriting/amplification. |
| **N12 / N13** | Hsueh et al. (2026), `arXiv:2612.00474` & Li et al. (2026), *EMNLP* | 355k Copilot logs & 7-LLM affective sycophancy audit | AI initiates style shifts 4.2x unasked; user distress boosts LLM sycophancy | Establishes ecological prevalence & why LLMs amplify conflict affect; neither includes a human sender-emotion RCT. |

---

## 4. The 5 Papers You Must Read Yourself Before Gate 2

To honor **Integrity Rule 3 ("Cite only what you read")** and build intuition before finalizing Study 1/2 designs, please read these 5 primary papers yourself (all are open-access or on arXiv, except #2's *Science* copy which may require institutional/preprint access):

1. **Abdulhai et al. (2026)** — *How LLMs Distort Our Written Language* (`https://arxiv.org/abs/2603.18161`)  
   *Why:* Shows empirically how even "grammar-only" edits double emotional vocabulary and erode personal voice—directly shaping Study 1's `Faithful` vs. `Polish` baseline.
2. **Cheng et al. (2026, *Science*)** — *Sycophantic AI decreases prosocial intentions and promotes dependence* (`https://doi.org/10.1126/science.aec8352`)  
   *Why:* Our biggest adjacent competitor and methodological benchmark for measuring interpersonal conflict outcomes in human RCTs.
3. **Yang et al. (2026)** — *Rewriting the Self: User Perceptions of AI-Mediated Cognitive Reframing* (`https://arxiv.org/abs/2610.34647`)  
   *Why:* Shows how AI rewriting changes a writer's *own* negative emotion while lowering ownership—essential for understanding why Study 2 needs both escalation and calming/ownership items.
4. **Williams-Ceci et al. (2024, PsyArXiv)** — *Biased AI Writing Assistants Shift Users' Attitudes on Societal Issues* (`https://doi.org/10.31234/osf.io/mhjn6`)  
   *Why:* Demonstrates experimentally *why* incorporating AI text into "your own writing" shifts internal beliefs more than passive reading (plus clean co-writing study design).
5. **Hagedorn, Klinger, & Sassenberg (2026, *Cyberpsychology*, open access)** — *AI-based writing assistants for emotional tone...* (`https://cyberpsychology.eu/article/view/41122`)  
   *Why:* Open-access full PDF showing exact vignette/negotiation methodology, tone manipulation checks, and how prior AI-MC emotion work was reviewed and published.

---

## 5. Sources Checked vs. Unverified / Inaccessible Boundaries

- **Verified directly via APIs and open HTML on 2026-12-21:** OpenAlex (`api.openalex.org`), arXiv (`export.arxiv.org` + `arxiv.org/html/2509.09645v2`, `2603.18161v2`, `2611.38526v1`, `2604.22503v3`), Crossref (`api.crossref.org`), PubMed E-utilities (`eutils.ncbi.nlm.nih.gov`), and Cyberpsychology open-access landing page (`cyberpsychology.eu/article/view/41122`).
- **Could NOT open / incomplete full-text verification:**
  - **Google Scholar & PsycINFO:** No open API queried in automated environment (PsycINFO is subscription-gated; partially mitigated via OpenAlex, Crossref, PubMed, and PsyArXiv DOI lookups).
  - **Wiley paywall (`10.1002/cb.70057`, Hass, Kirk, & Givi, 2025):** Returned HTTP `403` Cloudflare challenge—exact sample sizes per experiment and full stimuli not read.
  - **Waterloo UWSpace mirror (`uwspace.uwaterloo.ca/items/...`):** Returned anti-bot JS challenge—resolved instead via the published *PACMHCI* Crossref/OpenAlex record (`10.1145/3816942`).
  - **Paywalled full texts (Elsevier `10.1016/j.chbr.2026.101444`, ACM DL PDFs, *Science* `10.1126/science.aec8352`, *SPPS* `10.1177/19485506261444068`, classic psychology PDFs):** Metadata, abstracts, authors, years, and DOIs verified via OpenAlex/Crossref; full instrument wordings in paywalled PDFs were **not** inspected and must not be quoted as read until opened.
