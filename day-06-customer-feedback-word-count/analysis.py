"""
Day 6 — Customer Feedback Word Count (20-day Python + Data Analyst plan)
By Nitin Daunde — BTech AI & Data Science, fresher.

What this does:
1. Loads feedback.csv — 20 customer feedback comments + a 1-5 rating.
2. Cleans the text: lowercase, removes punctuation, drops stopwords
   (the, is, was, and, ...), so only meaningful words are counted.
3. Counts every word with collections.Counter and finds the most
   common words, plus total words, unique words and average words
   per feedback.
4. Splits the feedback by rating (happy 4-5 stars vs unhappy 1-2 stars)
   and counts the top words in each group.
5. Saves a bar chart of the top 10 words: top_words.png.

Run:  python3 analysis.py
Needs: pip install pandas matplotlib
"""

import re
from collections import Counter

import matplotlib.pyplot as plt
import pandas as pd

# A small stopword list — common words that carry no meaning here.
STOPWORDS = {
    "the", "is", "was", "and", "but", "a", "an", "i", "am", "me", "my",
    "with", "for", "this", "time", "it", "on", "too", "very", "be",
    "could", "did", "not", "of", "to", "in", "are", "as", "at", "by",
}

df = pd.read_csv("feedback.csv")
print(f"Loaded {len(df)} feedback comments")
print(f"Average rating: {df['rating'].mean():.2f} / 5")
print(f"Ratings: 5-star x{(df['rating'] == 5).sum()}, "
      f"4-star x{(df['rating'] == 4).sum()}, "
      f"3-star x{(df['rating'] == 3).sum()}, "
      f"1-2 star x{(df['rating'] <= 2).sum()}")


def clean_words(text):
    """Lowercase, keep only letters, drop stopwords."""
    words = re.findall(r"[a-z]+", str(text).lower())
    return [w for w in words if w not in STOPWORDS]


df["words"] = df["feedback"].apply(clean_words)
df["word_count"] = df["words"].apply(len)

all_words = [w for words in df["words"] for w in words]
counts = Counter(all_words)
top10 = counts.most_common(10)

print(f"\nTotal words (after removing stopwords): {len(all_words)}")
print(f"Unique words: {len(counts)}")
print(f"Average words per feedback: {df['word_count'].mean():.1f}")
print(f"Longest feedback: {df['word_count'].max()} words, "
      f"shortest: {df['word_count'].min()} words")
print("\nTop 10 most common words:")
for word, n in top10:
    print(f"  {word}: {n}")

# Happy (4-5 stars) vs unhappy (1-2 stars) — what do they talk about?
happy = Counter(w for words in df[df["rating"] >= 4]["words"] for w in words)
unhappy = Counter(w for words in df[df["rating"] <= 2]["words"] for w in words)
print("\nTop words in happy feedback (4-5 stars):",
      happy.most_common(5))
print("Top words in unhappy feedback (1-2 stars):",
      unhappy.most_common(5))

# Chart: top 10 words
words, freqs = zip(*top10)
plt.figure(figsize=(10, 6))
plt.barh(words[::-1], freqs[::-1], color="#2563eb")
plt.xlabel("Times mentioned")
plt.title("Top 10 words in customer feedback (20 comments)")
plt.tight_layout()
plt.savefig("top_words.png")
print("\nSaved chart: top_words.png")
print("\nDone — Day 6 complete.")
