# Search Log

All searches are logged with exact query string, database/API, date (`YYYY-MM-DD`), result count, and screening status.  
**Note on Unsearched / Blocked Sources:** Google Scholar (no API; anti-bot), PsycINFO (subscription database unavailable; covered indirectly via PubMed/OpenAlex/PsyArXiv), Wiley full text `10.1002/cb.70057` (`HTTP 403` Cloudflare), and Waterloo UWSpace (`Anti-bot JS challenge`, resolved via published ACM DOI `10.1145/3816942`).

---

## Round 1: Initial Lead Verification (2026-12-21)

| Date | Target Lead | Endpoint / Source Opened | Outcome |
|---|---|---|---|
| 2026-12-21 | Lead 1: Hancock et al. (2020) | OpenAlex DOI `10.1093/jcmc/zmz022` | Verified (`JCMC` 25(1), 89-100, 1,233 cites) |
| 2026-12-21 | Lead 2: Ben-Zion & Lazebnik (2026) | arXiv API `id_list=2607.11749` | Verified (`2607.11749v1`, 121 employees, 16,880 emails) |
| 2026-12-21 | Lead 3: Hagedorn et al. (2026) | Direct GET `https://cyberpsychology.eu/article/view/41122` | Verified (`HTTP 200`, DOI `10.5817/cp2026-4-1`, `N=1,532` + `408`) |
| 2026-12-21 | Lead 4: Zhang et al. (`uwspace.uwaterloo.ca`) | Direct GET Waterloo UWSpace -> Anti-bot; resolved via OpenAlex search `"Hi Alex Dear Dr Morgan politeness AI writing"` + Crossref | Verified published paper (`2026`, `PACMHCI`, DOI `10.1145/3816942`, `N=52`) |
| 2026-12-21 | Lead 5: Hass, Kirk, & Givi (2025) | Direct GET `10.1002/cb.70057` (`HTTP 403`); OpenAlex DOI `10.1002/cb.70057` | Verified abstract/metadata (author order: Hass, Kirk, Givi; 2025; 5 experiments) |
| 2026-12-21 | Lead 6: Kang & Molnar (2026) | OpenAlex search `"Kang Molnar disclosed AI gratitude friendliness hostility Michigan"` | Verified (`10.1016/j.chbr.2026.101444`, `N=1,022`, 2 experiments) |
| 2026-12-21 | Lead 7: Khadpe et al. (2025) | arXiv API `2509.09645` + `https://arxiv.org/html/2509.09645v2` | Verified (`2509.09645v2` / `10.1609/aies.v8i2.36641`, `N=399`; verbatim Limitations quote not found in Limitations section) |
| 2026-12-21 | Lead 8a/8b: Chen & Chen (2026) & Abdulhai et al. (2026) | arXiv API + HTML `2611.38526v1`; arXiv HTML `2603.18161v2` | Both verified directly (`2603.18161v2` Sec 4.6 confirms ~2x sentiment density & voice mismatch) |
| 2026-12-21 | Lead 9: Jakesch et al. (2023) | OpenAlex search `"Co-Writing with Opinionated Language Models Affects Users Views Jakesch"` + Crossref | Verified (`10.1145/3544548.3581196`, CHI 2023, `N=1,506`) |

---

## Round 2: Systematic Multi-Database Searches (2026-12-21)

### OpenAlex (`https://api.openalex.org/works`)

| Date | Query Label | Exact Search String & Filter | Returned | Screened In (Matrix IDs) & Screening Notes |
|---|---|---|---|---|
| 2026-12-21 | `aimc_sender_emotion` | `AI-mediated communication sender emotion emotional intensity` (no year filter) | 7 | Screened in L01, L03, N10, N01 (Mazzone 2026); remaining hits generic LLM/emotion tasks |
| 2026-12-21 | `aimc_rewriting_tone` | `AI writing assistant emotional tone rewriting interpersonal communication` (`publication_year:>2019`) | 7 | Screened in L03, L06, N11 (Meng 2025), N08 (Draxler 2024) |
| 2026-12-21 | `ai_conflict_apology` | `AI-generated message interpersonal conflict apology sender feelings` (`publication_year:>2021`) | 7 | Screened in N05 (Maheshka 2026), N06 (Cheng 2026 Science), P06 (Kato & Kato 2026) |
| 2026-12-21 | `ai_writing_ownership_agency` | `writing with AI ownership authenticity agency self-perception` (`publication_year:>2020`) | 7 | Screened in N08 (Draxler 2024), P07 (Kadoma 2024), P08 (Hwang 2025) |
| 2026-12-21 | `chatbot_relationship_rehearsal` | `chatbot relationship advice difficult conversations rehearsal` (`publication_year:>2021`) | 7 | Screened in N05 (Maheshka 2026); others clinical/coaching chatbots excluded |
| 2026-12-21 | `llm_exaggerates_emotion` | `LLM exaggerates emotion rewriting emotional intensification` (`publication_year:>2022`) | 7 | Screened in N01 (Mazzone 2026), L08b (Abdulhai 2026) |
| 2026-12-21 | `sycophancy_emotional_validation` | `sycophancy emotional validation interpersonal LLM` (`publication_year:>2022`) | 7 | Screened in N06 (Cheng 2026), N13 (Li et al. 2026 EMNLP) |
| 2026-12-21 | `self_perception_bem` | `Bem self-perception theory attitude change behavior` | 7 | Screened in P01 (Bem 1972), P05 (Yee & Bailenson 2009) |
| 2026-12-21 | `expressive_writing_pennebaker` | `Pennebaker expressive writing emotional disclosure health` | 7 | Screened in P02 (Pennebaker 1997) |
| 2026-12-21 | `affect_labeling_lieberman` | `Lieberman affect labeling putting feelings into words amygdala` | 7 | Screened in P03 (Lieberman et al. 2007) |
| 2026-12-21 | `venting_anger_rumination` | `Bushman venting anger rumination catharsis aggression` | 7 | Screened in P04 (Bushman 2002) |

### arXiv (`http://export.arxiv.org/api/query`)

| Date | Query Label | Exact Query String | Returned | Screened In (Matrix IDs) & Screening Notes |
|---|---|---|---|---|
| 2026-12-21 | `ax_aimc` | `(all:"AI-mediated communication" OR all:"AI writing assistant") AND (all:emotion OR all:interpersonal OR all:conflict OR all:sender)` | 10 | Screened in L07 (`2509.09645`), L08a (`2611.38526`), N02 (`2610.34647`), N12 (`2612.00474`) |
| 2026-12-21 | `ax_rewriting_emotion` | `(all:rewriting OR all:ghostwriting OR all:paraphrasing) AND (all:emotion OR all:emotional OR all:ownership OR all:authenticity) AND (all:LLM OR all:AI)` | 10 | Screened in N02 (`2610.34647`), N15 (`2608.00926`), N04 (`2310.03976`) |
| 2026-12-21 | `ax_conflict_advice` | `(all:"interpersonal conflict" OR all:"relationship advice" OR all:"difficult conversations") AND (all:LLM OR all:chatbot)` | 10 | Screened in N07 (`2606.21317`), N14 (`2609.13841`) |
| 2026-12-21 | `ax_agency_cowriting` | `(all:"co-writing" OR all:"writing with AI") AND (all:agency OR all:ownership OR all:self-perception OR all:attitude)` | 10 | Screened in N09 (`2404.03108`), plus `2604.22503v3` (Röttger et al. 2026 political co-writing; verified via arXiv HTML) |

### Crossref (`https://api.crossref.org/works`)

| Date | Query Label | Query String | Returned | Screened In |
|---|---|---|---|---|
| 2026-12-21 | `bem_1972` | `Self-perception theory Bem 1972 Advances in Experimental Social Psychology` | 2 | Verified P01 (`10.1016/s0065-2601(08)60024-6`) |
| 2026-12-21 | `pennebaker_1997` | `Writing about emotional experiences as a therapeutic process Pennebaker 1997` | 2 | Verified P02 (`10.1111/j.1467-9280.1997.tb00403.x`) |
| 2026-12-21 | `lieberman_2007` | `Putting feelings into words affect labeling disrupts amygdala Lieberman 2007` | 2 | Verified P03 (`10.1111/j.1467-9280.2007.01916.x`) |
| 2026-12-21 | `bushman_2002` | `Does venting anger feed or extinguish the flame Bushman 2002` | 2 | Verified P04 (`10.1177/0146167202289002`) |
| 2026-12-21 | `jakesch_2023` | `Co-Writing with Opinionated Language Models Affects Users Views Jakesch 2023` | 2 | Verified L09 (`10.1145/3544548.3581196`) |
| 2026-12-21 | `hohenstein_2023` | `Artificial intelligence in communication impacts language and social relationships Hohenstein 2023` | 2 | Verified N10 (`10.1038/s41598-023-30938-9`) |

### PubMed (`eutils.ncbi.nlm.nih.gov`)

| Date | Query Label | Exact Query Term | Returned | Screening Notes |
|---|---|---|---|---|
| 2026-12-21 | `pm_aimc_emotion` | `("AI-mediated" OR "generative AI" OR "language model") AND ("emotional expression" OR "interpersonal conflict" OR "ghostwriting")` | 5 | Screened; surfaced medical/clinical LLM empathy papers rather than interpersonal conflict rewriting |
| 2026-12-21 | `pm_affect_venting` | `("affect labeling"[Title/Abstract] OR "expressive writing"[Title/Abstract]) AND ("reappraisal"[Title/Abstract] OR "rumination"[Title/Abstract])` | 5 | Screened; confirmed clinical affect-labeling / expressive writing background supporting P02/P03 |

### Follow-Up Targeted DOI / arXiv HTML Checks (2026-12-21)

- Verified exact PsyArXiv preprint DOI `10.31234/osf.io/mhjn6` (`N03`, Williams-Ceci et al., 2024, `N=2,582`) via OpenAlex.
- Opened full arXiv HTML pages for `2509.09645v2` (Khadpe et al., 2025), `2611.38526v1` (Chen & Chen, 2026), `2603.18161v2` (Abdulhai et al., 2026), and `2604.22503v3` (Röttger et al., 2026, `N=2,939`).
- Total catalogued & verified entries in `lit/lit_matrix.csv`: **33** (`L01–L09` including `L08a/L08b`, `N01–N15`, `P01–P08`).
