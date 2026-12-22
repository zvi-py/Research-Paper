# Study 1: LLM Behaviour Audit Code

Reproducible pipeline for Study 1 (**no human subjects**): evaluates how 3+ live LLMs rewrite 60 fictional interpersonal conflict messages (`../stimuli.csv`) under 4 instructions (`Faithful`, `Polish`, `Amplify`, `Hit harder`).

## Environment Setup
1. Set your API key in environment variable `GEMINI_API_KEY` (never commit keys to Git).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run data collection (saves every raw API request/response untouched to `../data/raw_outputs.jsonl`):
   ```bash
   python run_study1_collect.py
   ```
4. Score outputs via deterministic lexical/claim diff + blind rubric judge (labeled automated pre-screen until human double-coding $\kappa$ validation):
   ```bash
   python score_study1.py
   ```
5. Run pre-specified & exploratory statistics and generate publication figures:
   ```bash
   python analyze_study1.py
   ```
