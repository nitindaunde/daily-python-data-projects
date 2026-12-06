# Day 6 — Customer Feedback Word Count

**20-day Python + Data Analyst plan — Day 6 of 20**

## What I did

I took 20 customer feedback comments about an online store (`feedback.csv`,
each with a 1–5 star rating) and counted which words customers use most —
with Python's `collections.Counter`.

Steps:
1. Loaded the 20 comments with Pandas.
2. Cleaned the text: lowercased it, kept only letters with a regex, and
   removed stopwords (`the`, `is`, `was`, `and`, ...) so only meaningful
   words are counted.
3. Counted every word, found the top 10, and split the count by happy
   (4–5 stars) vs unhappy (1–2 stars) feedback.
4. Saved a bar chart of the top 10 words.

## Results

| Finding | Result |
|---|---:|
| Feedback comments | 20 |
| Average rating | 3.9 / 5 (8× 5-star, 6× 4-star, 2× 3-star, 4× 1–2 star) |
| Total words (after removing stopwords) | 100 |
| Unique words | 31 |
| Average words per feedback | 5.0 (longest 6, shortest 4) |
| Most common word | **delivery — 10 times** |
| Next most common | quality 9, product 8, good 8, fast 7, excellent 7 |
| Then | price 6, customer 5, support 5, packaging 4 |

Top words in **happy** feedback (4–5 stars): delivery 8, fast 7, quality 7,
excellent 7, good 7 — customers praise fast delivery most.
Top words in **unhappy** feedback (1–2 stars): quality 2, customer 2,
support 2 — complaints mention quality and slow customer support.

## What I learned

Word counting turns messy text into a table you can act on: "delivery" and
"fast" dominate the happy comments, so fast delivery is the store's strength;
"support" shows up in the unhappy ones, so slow replies are the fix. A
stopword list matters — without it, "the" and "is" would top the chart and
hide the real words. `Counter.most_common()` is the one-line version of
`groupby` for text.

## Skills used

- Python, Pandas — `read_csv`, `apply`, `mean`
- Text cleaning — regex `[a-z]+`, lowercasing, stopword removal
- `collections.Counter` — `most_common()` for word frequency
- Matplotlib — horizontal bar chart, saving as PNG

## Files

- `feedback.csv` — 20 feedback comments + ratings
- `analysis.py` — the full script (run it with `python3 analysis.py`)
- `top_words.png` — chart: top 10 words in the feedback

## How to run

```bash
pip install pandas matplotlib
python3 analysis.py
```
