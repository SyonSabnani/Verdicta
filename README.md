# Verdicta 🏛️

A web application that analyzes product reviews and gives you the reality behind them — sentiment breakdown, key insights, and top recurring issues.

🔗 **Live Demo:** *(Will be added after Day 5 deployment on Render)*

## What Verdicta does
- Takes raw product reviews as input (one review per line)
- Cleans messy text using Regex (removes punctuation, extra spaces, noise)
- Analyzes sentiment and word frequency with Pandas + NumPy
- Uses a C++ module for fast sorting/ranking of word frequencies
- Displays a clean dashboard with positive/negative breakdown and top issues

## Tech Stack
- **Backend:** Python, Flask
- **Data Processing:** Pandas, NumPy, Regex
- **Performance:** C++ (sorting/ranking module)
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Deployment:** Render

## Run Locally
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

5-Day Build Plan

Day 1: Skeleton & Setup
Flask app setup, folder structure, light theme with blue/gold/navy color scheme, Git init + first commit.

Day 2: Frontend Input UI
Textarea for reviews, Analyze button, basic JS wiring (empty input check + placeholder result), full README with 5-day plan.

Day 3: Backend Processing
Regex text cleaning pipeline, Pandas DataFrame structure, NumPy sentiment scoring.

Day 4: API & Integration
Flask /analyze route, frontend fetch + result display, C++ module for sorting word frequencies.

Day 5: Polish, Testing & Deploy
Mobile responsiveness, edge case testing, Render deployment, final README update, LinkedIn post.