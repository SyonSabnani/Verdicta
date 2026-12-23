import re
import pandas as pd
import numpy as np

# Load sentiment words from files
def load_sentiment_words():
    positive = {}
    negative = {}

    with open("backend/positive_words.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line:
                word, weight = line.split(",")
                positive[word.strip().lower()] = int(weight)

    with open("backend/negative_words.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line:
                word, weight = line.split(",")
                negative[word.strip().lower()] = int(weight)

    return positive, negative


# Clean text using Regex
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)   # remove punctuation, numbers, symbols
    text = re.sub(r"\s+", " ", text).strip()  # remove extra spaces
    return text


# Analyze reviews
def analyze_reviews(raw_text):
    positive, negative = load_sentiment_words()

    # Split into reviews (one per line)
    reviews = [r.strip() for r in raw_text.split("\n") if r.strip()]

    cleaned_reviews = [clean_text(r) for r in reviews]

    # DataFrame with cleaned text
    df = pd.DataFrame({"review": cleaned_reviews})

    # Calculate sentiment score per review
    scores = []
    for review in df["review"]:
        words = review.split()
        score = 0
        for w in words:
            if w in positive:
                score += positive[w]
            if w in negative:
                score += negative[w]
        scores.append(score)

    df["score"] = scores

    # Classify
    df["sentiment"] = np.where(df["score"] > 0, "Positive",
                        np.where(df["score"] < 0, "Negative", "Neutral"))

    total = len(df)
    positive_pct = round((df["sentiment"] == "Positive").sum() / total * 100)
    negative_pct = round((df["sentiment"] == "Negative").sum() / total * 100)
    neutral_pct = round((df["sentiment"] == "Neutral").sum() / total * 100)

    # Word frequency
    all_words = " ".join(df["review"]).split()
    word_counts = pd.Series(all_words).value_counts()

    # Positive and negative top words
    pos_words = {w: c for w, c in word_counts.items() if w in positive}
    neg_words = {w: c for w, c in word_counts.items() if w in negative}

    top_good = sorted(pos_words.items(), key=lambda x: x[1], reverse=True)[:5]
    top_bad = sorted(neg_words.items(), key=lambda x: x[1], reverse=True)[:5]

    return {
        "total_reviews": total,
        "positive_pct": int(positive_pct),
        "negative_pct": int(negative_pct),
        "neutral_pct": int(neutral_pct),
        "top_good": top_good,
        "top_bad": top_bad,
    }