# Verdicta 🏛️

> **Paste your reviews. Get the verdict.**

Verdicta is a web application that cuts through the noise of product reviews — no fluff, no guesswork. It reads raw reviews, cleans them, weighs every word, and hands you the reality: sentiment distribution, top highlights, and recurring complaints, all in one clean dashboard.

🔗 **Live Demo:** [https://verdicta-405s.onrender.com](https://verdicta-405s.onrender.com)

---

## ⚡ What Verdicta Does

- **Takes raw reviews** — one per line, or separated by punctuation
- **Cleans the chaos** — Regex strips punctuation, numbers, symbols, and extra spaces
- **Weighs every word** — positive and negative words carry different weights (e.g., *amazing* hits harder than *good*)
- **Analyzes at scale** — Pandas + NumPy power the word-level sentiment distribution
- **Delivers the verdict** — a clean dashboard with weighted positive/negative/neutral breakdown and top issues

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| Backend | Python, Flask |
| Data Processing | Pandas, NumPy, Regex |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Deployment | Render (Gunicorn) |

## 🚀 Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

The 5-Day Build
Day 1 — Skeleton & Setup
Flask app setup, folder structure, light theme with blue/gold/navy color scheme, Git init + first commit.

Day 2 — Frontend Input UI
Textarea for reviews, Analyze button, JS wiring (empty input check + placeholder result), full README with 5-day plan.

Day 3 — Backend Processing
Regex text cleaning pipeline, Pandas DataFrame structure, NumPy sentiment scoring.

Day 4 — API & Integration
Flask /analyze route, frontend fetch + result display, edge-case testing.

Day 5 — Polish, Testing & Deploy
Mobile responsiveness, weighted word-level distribution, Render deployment, final README update, LinkedIn post.

⚠️ Limitations
Sentiment analysis is keyword-based — positive/negative word lists carry weights, and words outside the lists are treated as neutral.

Best results when reviews are separated by newlines or sentence-ending punctuation.