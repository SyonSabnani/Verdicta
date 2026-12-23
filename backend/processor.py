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
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Analyze reviews
def analyze_reviews(raw_text):
    positive, negative = load_sentiment_words()

    # Split by newline OR sentence-ending punctuation
    raw_reviews = re.split(r"[\n.!?]+", raw_text)
    reviews = [r.strip() for r in raw_reviews if r.strip()]

    if not reviews:
        return {
            "total_reviews": 0,
            "positive_pct": 0,
            "negative_pct": 0,
            "neutral_pct": 0,
            "top_good": [],
            "top_bad": [],
        }

    cleaned_reviews = [clean_text(r) for r in reviews]

    df = pd.DataFrame({"review": cleaned_reviews})

    # Weighted positive and negative scores per review
    pos_scores = []
    neg_scores = []
    for review in df["review"]:
        words = review.split()
        pos_total = sum(positive.get(w, 0) for w in words)
        neg_total = sum(abs(negative.get(w, 0)) for w in words)
        pos_scores.append(pos_total)
        neg_scores.append(neg_total)

    df["pos_score"] = pos_scores
    df["neg_score"] = neg_scores

    df["sentiment"] = np.where(df["pos_score"] > df["neg_score"], "Positive",
                        np.where(df["neg_score"] > df["pos_score"], "Negative", "Neutral"))

    total = len(df)
    positive_pct = round((df["sentiment"] == "Positive").sum() / total * 100)
    negative_pct = round((df["sentiment"] == "Negative").sum() / total * 100)
    neutral_pct = round((df["sentiment"] == "Neutral").sum() / total * 100)

    # Word frequency
    all_words = " ".join(df["review"]).split()
    word_counts = pd.Series(all_words).value_counts()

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