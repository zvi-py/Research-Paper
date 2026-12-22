# Cover Letter Draft & One-Page Plain-Language Summary (`publish/cover_letter_and_summary.md`)

**Status:** Draft prepared ahead of human data collection (`Study 2` pending IRB approval and completion). Update the bracketed empirical Study 2 placeholders *only* after pre-registered Study 2 human results exist.

---

## 1. Draft Cover Letter (Target: *Cyberpsychology* / *ACM CSCW* / *CHI SRC*)

**To:** The Editors, *[Target Venue Name]*  
**Date:** [Submission Date]  
**Subject:** Manuscript Submission — *"Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression"*

Dear Editors,

We are pleased to submit our manuscript, *"Is AI Rewiring the Human Mind? The Psychological Consequences of AI-Mediated Emotional Expression"*, for consideration as a [research article / extended abstract] in *[Target Venue Name]*.

Large language models are increasingly used as interpersonal writing assistants when people navigate awkward or hurtful personal conflicts. Prior AI-Mediated Communication (AI-MC) research has established that AI rewriting shifts emotional tone and shapes how *recipients* judge the sender, and recent conflict studies show that third-person chatbot advice increases senders' conviction of being right. However, whether asking an AI to rewrite a *first-person conflict message* alters the **sender's own felt hurt, anger, and appraisal of the conflict** remains untested.

In this two-part investigation:
- **Study 1** audits how modern LLMs rewrite 60 fictional interpersonal conflict drafts under four realistic user prompts (*Faithful*, *Polish*, *Amplify*, *Hit harder*), documenting systematic unrequested injection of emotional claims, intensifiers, blame, and fabricated relational histories.
- **Study 2** [in progress / completed] tests the downstream human causal effect in a pre-registered 3-arm randomized experiment comparing *Own words*, *Faithful AI*, and *Amplified AI* rewrites at baseline (`T0`), immediately post-exposure (`T1`), and 24 hours later (`T2`).

This work is original, has not been published or submitted elsewhere, and follows transparent open-science practices (pre-registration on OSF, anonymized data/code repository with DOI, and full AI-assistance disclosure). All authors approve the manuscript for submission.

Sincerely,

**Zaveriya Salim Mulla**  
Third Year Artificial Intelligence and Data Science Student, India  
Email: `zaveriya.edu@gmail.com` | LinkedIn: https://linkedin.com/in/zaveriya | Linktree / All Links: https://zvi-links.ai.studio/ | [ORCID: To be linked]

*(Note for CHI 2027 Student Research Competition: Per official CHI 2027 SRC rules, advisors/supervisors are acknowledged rather than listed as co-authors.)*

---

## 2. One-Page Plain-Language Summary (For Faculty Mentor & Collaborators)

### What We Are Studying
Many people paste messy drafts about personal disagreements into AI chatbots and ask them to *"make this sound sadder"* or *"make it hit harder"*. Anecdotally, the AI often writes stronger claims than the user originally felt (for example turning *"I was a bit let down"* into *"I feel completely broken and exhausted"*). Reading those words written in our own first-person voice may loop back onto us—either amplifying our hurt and anger via **self-perception** (`Bem, 1972`), or conversely calming us down via **affect labeling** (`Lieberman et al., 2007`).

### What We Found So Far (Study 1 Live Empirical Audit)
On `2026-12-21`, we tested 60 fictional interpersonal conflict drafts (across friends, partners, roommates, and family) under four prompts on live LLM endpoints (`gemini-3.5-flash-lite` full `240`-output dataset + pilot diagnostics on throttled secondary models). Even mild conflict drafts acquired dramatic emotional claims, absolutist wording (*always*, *completely*), and invented interpersonal histories under emotional rewriting instructions, whereas explicit meaning-preservation instructions sharply curtailed distortion.

### What Comes Next (Study 2 Human Experiment)
To test whether those AI-added words actually change how the *writer* feels, we designed a minimal-risk, 3-arm randomized online experiment (`N = 471` target valid completers for $d = 0.35$ at 80% power; `628` recruited allowing 25% 24h attrition) comparing: (1) **Own words**, (2) **Faithful AI**, and (3) **Amplified AI**, measured at baseline (`T0`), immediately after reading/editing the final message (`T1`), and 24 hours later (`T2`).

### What We Ask From Mentors & Collaborators
1. Faculty supervision and institutional ethics review sign-off for minimal-risk Study 2 (`study2/ethics/`).
2. Review of the Study 2 vignette realism, 1–7 state hurt/anger items, and de-identified AI API privacy workflow before launch.
