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

    # Count positive, negative, and neutral words across all reviews
    total_pos_weight = 0
    total_neg_weight = 0
    total_neutral_words = 0

    for review in df["review"]:
        words = review.split()
        for w in words:
            if w in positive:
                total_pos_weight += positive[w]
            elif w in negative:
                total_neg_weight += abs(negative[w])
            else:
                total_neutral_words += 1

    total_weight = total_pos_weight + total_neg_weight + total_neutral_words

    if total_weight == 0:
        positive_pct = negative_pct = neutral_pct = 0
    else:
        positive_pct = round(total_pos_weight / total_weight * 100)
        negative_pct = round(total_neg_weight / total_weight * 100)
        neutral_pct = 100 - positive_pct - negative_pct

    total_reviews = len(df)

    # Word frequency
    all_words = " ".join(df["review"]).split()
    word_counts = pd.Series(all_words).value_counts()

    pos_words = {w: c for w, c in word_counts.items() if w in positive}
    neg_words = {w: c for w, c in word_counts.items() if w in negative}

    top_good = sorted(pos_words.items(), key=lambda x: x[1], reverse=True)[:5]
    top_bad = sorted(neg_words.items(), key=lambda x: x[1], reverse=True)[:5]

    return {
        "total_reviews": total_reviews,
        "positive_pct": int(positive_pct),
        "negative_pct": int(negative_pct),
        "neutral_pct": int(neutral_pct),
        "top_good": top_good,
        "top_bad": top_bad,
    }